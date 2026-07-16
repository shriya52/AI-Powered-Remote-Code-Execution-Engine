# Security Notes

## Current Sandbox Protections

* Non-root execution
* Read-only filesystem
* Memory limits
* CPU limits
* Network isolation
* Dropped Linux capabilities
* Writable tmpfs only

## Container Escape Risks

Potential attack vectors:

* Privilege escalation
* Namespace escape
* Kernel vulnerabilities
* Docker daemon exposure

## Dangerous System Calls

The following operations should be restricted through Seccomp/AppArmor profiles:

* mount
* clone
* unshare
* ptrace

## Docker Socket Risk

Access to the Docker socket effectively grants control over the host.

The worker process should never run as root.

Future production deployment should consider:

* Remote Docker daemon with TLS
* Docker-in-Docker
* Additional sandboxing layers

## Future Language Support

When C++, Java, Rust, or other compiled languages are added:

* Compilation must occur inside the sandbox.
* Compilation must never occur on the host machine.
* Compiler execution must follow the same security restrictions as runtime execution.

## Future Hardening

Potential future additions:

* Custom Seccomp profile
* AppArmor profile
* gVisor
* Firecracker microVMs
* Additional syscall filtering


# AI Privacy Layer

## AI Provider

The platform uses an AI provider abstraction layer.

Current provider:
- OpenAI

Future providers can be added without changing the rest of the application.

Examples:
- Anthropic
- Ollama
- Local LLMs

---

## Privacy Protection

Before any source code is sent to an AI model, it passes through a sanitization layer.

The sanitizer currently removes:

- API Keys
- Email Addresses
- Source Code Comments

This helps prevent accidental disclosure of sensitive information.

Future improvements:

- JWT Token Removal
- Database URL Removal
- AWS Key Detection
- GitHub Token Detection
- Password Detection
- Secret Scanning
