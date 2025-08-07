#!/usr/bin/env python3
"""
Standalone Database Investigation Script
Direct PostgreSQL connection to investigate UUID f24ae60d-b908-4787-a890-bcd7e790929a
"""

import psycopg2
import json
from datetime import datetime

# Database connection parameters
DB_CONFIG = {
    'host': '16.16.12.122',
    'port': 5432,
    'database': 'postgres',
    'user': 'postgres',
    'password': 'a4+Sa.fE2oi,lqPsi,lqP+Sza'
}

UUID_TO_INVESTIGATE = 'f24ae60d-b908-4787-a890-bcd7e790929a'

def connect_to_database():
    """Connect to PostgreSQL database"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return None

def investigate_database_schema(cursor):
    """Discover database schema for analysis tables"""
    print("\n" + "="*80)
    print("🔍 DATABASE SCHEMA DISCOVERY")
    print("="*80)
    
    # Get all analysis-related tables
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name LIKE '%analysis%'
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    print(f"📋 Found {len(tables)} analysis-related tables:")
    
    for table in tables:
        table_name = table[0]
        print(f"\n📋 TABLE: {table_name}")
        
        # Get column information
        cursor.execute("""
            SELECT column_name, data_type, is_nullable, column_default
            FROM information_schema.columns 
            WHERE table_name = %s 
            ORDER BY ordinal_position;
        """, [table_name])
        
        columns = cursor.fetchall()
        for col in columns:
            col_name, data_type, nullable, default = col
            print(f"  • {col_name} ({data_type}) - Nullable: {nullable}")

def search_uuid_in_analysis_requests(cursor, uuid):
    """Search for UUID in analysis_requests table"""
    print(f"\n🔍 SEARCHING analysis_requests FOR UUID: {uuid}")
    
    cursor.execute("""
        SELECT id, status, analysis_level, perspective, created_at, started_at, completed_at, 
               task_id, error_message, overall_score, credit_cost, user_id
        FROM analysis_requests 
        WHERE id = %s;
    """, [uuid])
    
    request_data = cursor.fetchone()
    if request_data:
        print("✅ FOUND in analysis_requests:")
        fields = ['id', 'status', 'analysis_level', 'perspective', 'created_at', 'started_at', 
                 'completed_at', 'task_id', 'error_message', 'overall_score', 'credit_cost', 'user_id']
        for i, field in enumerate(fields):
            print(f"  {field}: {request_data[i]}")
        return True
    else:
        print("❌ NOT found in analysis_requests")
        return False

def search_uuid_in_analysis_results(cursor, uuid):
    """Search for UUID in analysis_results table"""
    print(f"\n🔍 SEARCHING analysis_results FOR REQUEST UUID: {uuid}")
    
    cursor.execute("""
        SELECT ar.id, ar.status, ar.score, at.component_type, at.name, ar.created_at, 
               ar.started_at, ar.completed_at, ar.error_message, ar.task_id, ar.result_data
        FROM analysis_results ar
        JOIN analysis_types at ON ar.analysis_type_id = at.id
        WHERE ar.request_id = %s
        ORDER BY at.component_type;
    """, [uuid])
    
    results_data = cursor.fetchall()
    if results_data:
        print(f"✅ Found {len(results_data)} records in analysis_results:")
        for result in results_data:
            result_id, status, score, component_type, name, created_at, started_at, completed_at, error_message, task_id, result_data = result
            print(f"\n  🔹 {component_type.upper()}:")
            print(f"    Result ID: {result_id}")
            print(f"    Status: {status}")
            print(f"    Score: {score}")
            print(f"    Created: {created_at}")
            print(f"    Started: {started_at}")
            print(f"    Completed: {completed_at}")
            print(f"    Task ID: {task_id}")
            
            if error_message:
                print(f"    ❌ Error: {error_message}")
            
            # Analyze result_data JSON
            if result_data:
                print(f"    📄 Result Data Keys: {list(result_data.keys())}")
                if 'raw_response' in result_data:
                    response = result_data['raw_response']
                    response_length = len(str(response))
                    print(f"    📝 Claude Response Length: {response_length} characters")
                    
                    # Show preview of Claude response
                    if response_length > 0:
                        preview = str(response)[:200] + "..." if response_length > 200 else str(response)
                        print(f"    📖 Claude Response Preview: {preview}")
                else:
                    print(f"    ⚠️  No 'raw_response' key found")
                    print(f"    📄 Full JSON: {result_data}")
            else:
                print(f"    ❌ Result Data: NULL/Empty")
        
        return len(results_data)
    else:
        print("❌ NO records found in analysis_results")
        return 0

def analyze_parallel_processing_state(cursor, uuid):
    """Analyze the state of parallel processing"""
    print(f"\n🔍 PARALLEL PROCESSING STATE ANALYSIS")
    
    # Count components by status
    cursor.execute("""
        SELECT ar.status, COUNT(*) as count
        FROM analysis_results ar
        WHERE ar.request_id = %s
        GROUP BY ar.status
        ORDER BY ar.status;
    """, [uuid])
    
    status_counts = cursor.fetchall()
    print(f"📊 COMPONENT STATUS DISTRIBUTION:")
    total_components = 0
    for status, count in status_counts:
        print(f"  {status}: {count} components")
        total_components += count
    
    print(f"  TOTAL: {total_components} components")
    
    # Check for anomalies: components with Claude data but wrong status
    cursor.execute("""
        SELECT at.component_type, ar.status, 
               CASE 
                 WHEN ar.result_data IS NOT NULL AND ar.result_data::text != '{}' THEN 'HAS_DATA'
                 ELSE 'NO_DATA'
               END as has_data,
               ar.started_at, ar.completed_at,
               CASE 
                 WHEN ar.result_data->'raw_response' IS NOT NULL THEN 'HAS_CLAUDE_RESPONSE'
                 ELSE 'NO_CLAUDE_RESPONSE'
               END as has_claude_response
        FROM analysis_results ar
        JOIN analysis_types at ON ar.analysis_type_id = at.id
        WHERE ar.request_id = %s
        ORDER BY at.component_type;
    """, [uuid])
    
    component_details = cursor.fetchall()
    print(f"\n🔍 DETAILED COMPONENT STATE:")
    anomalies_found = []
    
    for component, status, has_data, started, completed, has_claude_response in component_details:
        print(f"  {component}: Status={status}, Data={has_data}, Claude={has_claude_response}")
        print(f"    Started={started}, Completed={completed}")
        
        # Critical anomaly detection
        if has_claude_response == 'HAS_CLAUDE_RESPONSE' and status != 'completed':
            anomaly = f"🚨 CRITICAL ANOMALY: {component} has Claude response but status is '{status}'"
            print(f"    {anomaly}")
            anomalies_found.append(anomaly)
    
    if anomalies_found:
        print(f"\n🚨 CRITICAL FINDINGS:")
        for anomaly in anomalies_found:
            print(f"  {anomaly}")
        print(f"\n💡 ANALYSIS: This indicates parallel processing received Claude responses")
        print(f"   but failed to properly mark futures as completed, causing the timeout.")
    
    return anomalies_found

def check_pdf_and_job_description(cursor, uuid):
    """Check if PDF data and job description exist"""
    print(f"\n🔍 CHECKING PDF DATA AND JOB DESCRIPTION")
    
    cursor.execute("""
        SELECT 
            CASE WHEN resume_pdf_data IS NOT NULL THEN 'YES' ELSE 'NO' END as has_pdf,
            CASE WHEN resume_pdf_data IS NOT NULL THEN LENGTH(resume_pdf_data) ELSE 0 END as pdf_size,
            resume_filename,
            LENGTH(job_description) as job_desc_length,
            SUBSTRING(job_description, 1, 100) as job_desc_preview
        FROM analysis_requests 
        WHERE id = %s;
    """, [uuid])
    
    data = cursor.fetchone()
    if data:
        has_pdf, pdf_size, filename, job_desc_length, job_desc_preview = data
        print(f"📄 PDF Data: {has_pdf} ({pdf_size} bytes)")
        print(f"📄 PDF Filename: {filename}")
        print(f"📄 Job Description Length: {job_desc_length} characters")
        print(f"📄 Job Description Preview: {job_desc_preview}...")

def main():
    """Main investigation function"""
    print("🚀 STARTING CRITICAL DATABASE INVESTIGATION")
    print(f"🎯 Target UUID: {UUID_TO_INVESTIGATE}")
    
    conn = connect_to_database()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        
        # Step 1: Database schema discovery
        investigate_database_schema(cursor)
        
        # Step 2: Search for UUID in main tables
        found_in_requests = search_uuid_in_analysis_requests(cursor, UUID_TO_INVESTIGATE)
        
        if found_in_requests:
            # Step 3: Search for related analysis results
            num_results = search_uuid_in_analysis_results(cursor, UUID_TO_INVESTIGATE)
            
            # Step 4: Check PDF and job description data
            check_pdf_and_job_description(cursor, UUID_TO_INVESTIGATE)
            
            # Step 5: Analyze parallel processing state
            anomalies = analyze_parallel_processing_state(cursor, UUID_TO_INVESTIGATE)
            
            print(f"\n" + "="*80)
            print("🎯 INVESTIGATION SUMMARY")
            print("="*80)
            print(f"✅ Found analysis request: {UUID_TO_INVESTIGATE}")
            print(f"✅ Found {num_results} analysis result components")
            
            if anomalies:
                print(f"🚨 Found {len(anomalies)} critical anomalies!")
                print("💡 Root cause likely: Parallel processing future completion issue")
            else:
                print("ℹ️  No obvious anomalies detected")
        else:
            print(f"\n❌ UUID {UUID_TO_INVESTIGATE} not found in database")
            
    except Exception as e:
        print(f"❌ Investigation failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    main()