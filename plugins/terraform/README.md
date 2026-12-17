# Terraform

English · [简体中文](README.zh-CN.md)

Initialize, validate, plan, apply and format Terraform configurations, switch workspaces, and write
configurations faster with snippets, with Terraform or OpenTofu. This is a tool plugin: it adds
commands to the command palette, the folder menu of the file tree and the editor menu. Terraform
files show Validate and Plan on the plugin toolbar. The plugin has no key binding.

## Requirements

The plugin starts these programs:

| Program      | Platform        | Used for                                      |
| ------------ | --------------- | --------------------------------------------- |
| `terraform`  | all             | Every command except Validate, with Terraform |
| `tofu`       | all             | Every command except Validate, with OpenTofu  |
| `sh`         | macOS and Linux | Validate                                      |
| `powershell` | Windows         | Validate                                      |

`sh` and Windows PowerShell come with the system. Install Terraform or OpenTofu and choose it in the
Program setting:

- **Terraform:** on macOS, `brew tap hashicorp/tap` and then `brew install hashicorp/tap/terraform`.
  On Linux and Windows, the packages and installers from developer.hashicorp.com/terraform/install,
  or `winget install Hashicorp.Terraform` on Windows.
- **OpenTofu:** on macOS, `brew install opentofu`. On Linux and Windows, the packages and installers
  from opentofu.org/docs/intro/install.

## Commands

| Command | What it does |
| ------- | ------------ |
| Terraform: Init | Saves all files and runs `terraform init` in the terminal, in the project folder. |
| Terraform: Validate | Saves all files and runs `terraform validate` in the background, in the project folder. |
| Terraform: Plan | Saves all files and runs `terraform plan` in the terminal. |
| Terraform: Apply | Asks for confirmation, saves all files and runs `terraform apply` in the terminal. Terraform shows the plan and asks you to type `yes` before it changes anything. |
| Terraform: Format | Saves all files and runs `terraform fmt` in the terminal, which rewrites the configuration files in the project folder in the canonical style. |
| Terraform: Format Current File | Formats the current `.tf`, `.tfvars` or `.tofu` document in the editor with `terraform fmt -`, without saving it. Also in the editor menu as Format with Terraform. Undo restores the previous text. |
| Terraform: List Workspaces | Runs `terraform workspace list` in the terminal. The current workspace is marked with `*`. |
| Terraform: Select Workspace | Asks for a workspace name and runs `terraform workspace select <name>` in the terminal. |

With the Program setting on OpenTofu, the commands run `tofu` instead of `terraform`.

**Where they appear.** The commands are available when the project folder contains a `.tf`,
`.tf.json`, `.tofu` or `.tofu.json` file. Init, Validate, Plan, Apply and Format are also in the
folder menu of the file tree. Format Current File is available for `.tf`, `.tfvars` and `.tofu`
documents. These documents also show plugin toolbar buttons for Validate and Plan.

**Problems.** Validate shows errors and warnings as diagnostics at their file and line. A new run
replaces the previous results. Run Init first, since Validate needs the providers and modules that
Init installs. In the terminal output of Init, Plan and Apply, lines such as `on main.tf line 12`
become links. Hold ⌘ (Ctrl on Windows and Linux) and click to open the file at that line.

**Workspaces.** Select Workspace asks for the name every time. Plan and Apply use the selected
workspace.

## Snippets

Type a prefix and pick the snippet from the completion list, or use Insert Snippet in the command
palette: `terraform` (required providers), `provider`, `provider-alias`, `resource`, `data`,
`variable`, `variable-validation`, `variable-sensitive`, `output`, `locals`, `module`,
`module-registry`, `backend-s3`, `backend-remote` (HCP Terraform), `for_each`, `count`, `dynamic`,
`lifecycle`, `moved`, `import`, `removed`, `check` and `precondition`.

## Settings

| Setting | Values | Default |
| ------- | ------ | ------- |
| Program | Terraform (terraform), OpenTofu (tofu) | Terraform (terraform) |

## Known limits

- The commands run in the project folder. A configuration in a subfolder needs that folder opened
  as the project.
- Format formats only the files in the project folder, not those in subfolders. Run
  `terraform fmt -recursive` in the terminal for modules in subfolders.
- Plan and Apply use your credentials and contact the real providers. Variables come from
  `terraform.tfvars` and `*.auto.tfvars`, or Terraform asks for them in the terminal. Other variable
  files are not chosen by the plugin.
- Select Workspace selects an existing workspace. Create one with `terraform workspace new <name>`
  in the terminal.
- The snippets also appear in other HCL files, such as Packer and Nomad files, since they share the
  HCL language.
- Validate on macOS and Linux reports problems by line only, without a column.
- In a remote project the commands run on the remote host, which needs Terraform or OpenTofu
  installed.
