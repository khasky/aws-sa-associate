# Examples (hands-on)

These samples back the guides in [`docs/`](../docs/). They are for learning, not copy-paste production.

## Safety

- Use a **dedicated AWS account** or sandbox OU for experiments.
- Review **IAM** resources in templates before deployment.
- **Tear down** stacks when finished to avoid ongoing charges (NAT Gateways, ALBs, etc.).

## Layout

| Path | Description |
|------|-------------|
| [cloudformation/](cloudformation/) | Sample templates |
| [cli/common-commands.sh](cli/common-commands.sh) | Shell snippets for CLI workflows |
| [python/boto3_examples.py](python/boto3_examples.py) | boto3 examples |

## Quick start

```bash
cd examples
# Linux/macOS/Git Bash
bash cli/common-commands.sh

# Python
pip install -r python/requirements.txt
python python/boto3_examples.py
```

On Windows PowerShell, run the equivalent `aws` commands from the script manually or use **Git Bash** / **WSL** for the `.sh` file.

## Related documentation

- [docs/10-hands-on-code-reference.md](../docs/10-hands-on-code-reference.md)
