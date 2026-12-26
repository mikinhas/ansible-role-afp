# ansible-role-afp

Install [netatalk](https://netatalk.io) and configure an AFP share on Debian and Ubuntu.

The role creates a dedicated system user, the shared directory and `/etc/netatalk/afp.conf`.

## Variables

| Variable | Default | Description |
| --- | --- | --- |
| `afp_user` | `afp` | System user created by the role (`root` is refused) |
| `afp_user_password` | unset | Hashed password for `afp_user`, required to log in |
| `afp_share` | `test` | Share name |
| `afp_share_path` | `/srv/afp` | Shared directory |
| `afp_share_owner` | `{{ afp_user }}` | Owner of the shared directory |
| `afp_share_group` | `{{ afp_user }}` | Group of the shared directory |
| `afp_share_mode` | `"0755"` | Mode of the shared directory |
| `afp_valid_users` | `{{ afp_user }}` | Users and/or `@groups` allowed on the share, space separated |
| `afp_file_permissions` | `"0775"` | Permissions of files created through AFP |
| `afp_directory_permissions` | `"0775"` | Permissions of directories created through AFP |

## Example

```yaml
- hosts: servers
  roles:
    - role: ansible-role-afp
      vars:
        afp_share: backup
        afp_share_path: /srv/backup
        afp_user_password: "{{ 'secret' | password_hash('sha512') }}"
```

## Tests

```sh
pip install -r requirements.txt
molecule test
```

Requires Vagrant and VirtualBox.

## License

MIT
