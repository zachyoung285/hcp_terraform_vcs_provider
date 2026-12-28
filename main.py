import requests

DEFAULT_HOSTNAME = "https://app.terraform.io"

"""Create GitLab VCS provider"""
def create_gitlab_provider(gitlab_pat, hcp_terraform_organization_name, request_headers, organization_scoped=True):
  provider_response = requests.post(
    f"{DEFAULT_HOSTNAME}/api/v2/organizations/{hcp_terraform_organization_name}",
    headers=request_headers,
    json = {
      "data": {
        "type": "oauth-clients",
        "attributes": {
          "service-provider": "gitlab",
          "http-url": "https://gitlab.com",
          "api-url": "https://gitlab.com/api/v4",
          "oauth-token-string": f"{gitlab_pat}",
          "organization-scoped": organization_scoped
        }
      }
    }
  )

  if provider_response.status_code != 201:
    raise ValueError("GitLab VCS Provider did not create.")

  gitlab_provider_id = provider_response.json()["data"]["id"]

  return gitlab_provider_id
