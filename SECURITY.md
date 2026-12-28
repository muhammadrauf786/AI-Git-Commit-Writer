# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: the staged diff is uploaded to the model provider verbatim, verified, with no secret masking, preview or warning. A staged environment file or hardcoded token will leave the machine. The diff is unfenced prompt input, so a crafted comment or filename can steer the suggested messages. Selecting an option commits immediately with no edit or confirmation step.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
