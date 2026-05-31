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
