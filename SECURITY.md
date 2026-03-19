# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it responsibly.

### How to Report

1. **Do NOT** create a public GitHub issue for security vulnerabilities
2. Email the maintainers or use [GitHub Security Advisories](https://github.com/DrWeems/entegral-health-analytics-engine/security/advisories/new)
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

### Response Timeline

- **Acknowledgment**: Within 48 hours
- **Initial assessment**: Within 1 week
- **Fix and disclosure**: Coordinated with reporter

## Security Best Practices

When deploying or using this project:

- Keep all dependencies up to date
- Use environment variables for sensitive configuration
- Do not commit secrets or credentials to the repository
- Review the `.gitignore` file to ensure sensitive files are excluded
- Use HTTPS for all deployments
- Enable authentication for production deployments with sensitive data

## Scope

This security policy covers the core `entegral` Python package and the Streamlit dashboard application.
