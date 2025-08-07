# Credit Management Commands

This directory contains Django management commands for managing credits in the system.

## Add Credits to a User

The `add_credits` command allows you to add credits to a specific user account.

### Usage

To add credits, run the following command from the project root:

```bash
python manage.py add_credits <email> <amount> [--reason "Reason for adding credits"]
```

### Arguments

- `email`: The email address of the user to add credits to
- `amount`: The number of credits to add (integer)
- `--reason`: (Optional) Reason for adding credits (default: "Manual credit allocation for testing")

### Example

To add 500 credits to the test account `feedback@prototypearena.ai`:

```bash
python manage.py add_credits feedback@prototypearena.ai 500 --reason "Test account credits for feature testing"
```

### How It Works

1. The command finds the user by email
2. It uses the `CreditService.adjust_credits` method to add credits to the user's account
3. A transaction record is created in the system with the reason provided
4. The credits are immediately available for use

### Notes

- The command will output confirmation when credits are successfully added
- It will display an error message if the user doesn't exist or if there's a problem adding credits
- This command affects the user's purchased credits balance, not subscription credits