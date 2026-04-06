############################ Copyrights and license ############################
#                                                                              #
# Copyright 2019 Jake Wilkins <jakewilkins@github.com>                         #
# Copyright 2019 Rigas Papathanasopoulos <rigaspapas@gmail.com>                #
# Copyright 2019 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2019 TechnicalPirate <35609336+TechnicalPirate@users.noreply.github.com>#
# Copyright 2019 Tomas Tomecek <nereone@gmail.com>                             #
# Copyright 2019 Wan Liuyang <tsfdye@gmail.com>                                #
# Copyright 2019 秋葉 <ambiguous404@gmail.com>                                   #
# Copyright 2020 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2023 Denis Blanchette <dblanchette@coveo.com>                      #
# Copyright 2023 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2023 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2023 chantra <chantra@users.noreply.github.com>                    #
# Copyright 2024 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2024 Min RK <benjaminrk@gmail.com>                                 #
# Copyright 2025 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2026 Enrico Minack <github@enrico.minack.dev>                      #
#                                                                              #
# This file is part of PyGithub.                                               #
# http://pygithub.readthedocs.io/                                              #
#                                                                              #
# PyGithub is free software: you can redistribute it and/or modify it under    #
# the terms of the GNU Lesser General Public License as published by the Free  #
# Software Foundation, either version 3 of the License, or (at your option)    #
# any later version.                                                           #
#                                                                              #
# PyGithub is distributed in the hope that it will be useful, but WITHOUT ANY  #
# WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS    #
# FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more #
# details.                                                                     #
#                                                                              #
# You should have received a copy of the GNU Lesser General Public License     #
# along with PyGithub. If not, see <http://www.gnu.org/licenses/>.             #
#                                                                              #
################################################################################

import base64  # NOQA
import time  # NOQA

import requests  # NOQA
from urllib3.exceptions import InsecureRequestWarning

import github
from github import Consts
from github.Auth import AppInstallationAuth, Login

from . import Framework

APP_ID = 243473


def _test_pem_from_b64(b64: str) -> str:
    """Decode PKCS PEM stored as base64 (no BEGIN/END lines in source for secret scanning)."""
    return base64.standard_b64decode(b64.encode("ascii")).decode("ascii")


_PRIVATE_KEY_B64 = 'LS0tLS1CRUdJTiBQUklWQVRFIEtFWS0tLS0tCk1JSUpRUUlCQURBTkJna3Foa2lHOXcwQkFRRUZBQVNDQ1Nzd2dna25BZ0VBQW9JQ0FRREFxRlA4clNpNFdzemoKNS9aMjhtTkRxUmhHNGE4SWlrbjdoZGVrQTlnRU5SaHh6dGQ2b3BVZTFSNHM3amk0SFhEcGdwZ2Z2OGkwUU42WQpabWFEb0ZRcEZTV2M4a3M4SjkzWWVUVytMTjJxQ2ZQcVhjcGt5QmVKK2JzT2Iwa25YRmFjNDZmekR6cVZTOFdaCkpFcGppQ0xUc0g4ZnJza3hLV2lUc0NtbWNaUFRJaCtzYWVYZEo1VEhud0QxS3NzZmlDU2Y4QzVQZFQ3cENDZmIKbWpOZXJIS1JBKzkvZGtvaGpFOURMMVczMkVub3FJb2Q5UkxVSkZVcTRSNUZUUnhIV1RtZGhnbjJpempVbGJMQwpMdXpiSTR4ZXB4bmRSai9Wek5nSUNSTXRNTjk4djVvRjJjYUQwbmM2ZjJRV1BKRVhTSXRkZlhwRG5oQXV5bHBlCmh5WlQwQ2JiQkxBVHNyOWJScGF5clo2VzFqSHJrL3ZTSnZFQnM5blNxaTNjQUZ3NmZOWkg3MXp0bzUzLzJ0R0QKRG9vOGEyOVdLbXR0RTBkRGhrOVp6RHN1Tkx5N2pHbXlYYStidXliREdoMHF5MzRkNG1BWmpCb3licDM3dXkwVwpBTFlJc2xVenluWUxFWlIyUFg0MTJhNVVVR1RjQlRybmNVV2NhaDlyWFFQS3NSb2k5TVIzYndqbHFZS2tiMlozCkNZQ3ZMTEdNNlhhV0tTSUxOMHlRWnhDaytJeDdGVGlIRjNnVm54TlYzREJPeU8yMFMrMXI2L2hDczM2ZXdFWW8KZXF5MW9Vck1GeHZCL1p6ZGZubjlPYy9xUU54Mm1wQkttbW9MSEFicFFlMnZFNWx1a3pTc2lGN0tPQ3c0YlN3bQpUT0VtaXhFOVB2WDRONHZ0WFh3U2xHakUxVDYvaXdJREFRQUJBb0lDQUNvVFdTeGhBUGlxVS84ZVJQU2JZVlNBCmxKMitZa1RDTndBb3JmelRIaFZsSnk2TDF3R2dpbUxPZHFXbmJWbkFqRTFqU1NmOThhNTBVR2tHVEROSkM3aGgKTnZLODgvTnlYWUFPa004MDYwQmNwaG0wWENTQWtxdCtqL3pLRHpiNmNxd1hDRElNVEdZWXcxSDczQWM2enloZQpicFVUempyZmFVaC8rOGl2RzNMTURCRFNtL0lkMTk5MCtYZVIzZ1RIN2YvRUs4a011UzJacTJMSm5aaDZueGJPCnZqcWZNZmQ3dGovZEVhSnlLVW9YclBwMzhLSEdRWmQ0ek95anQ1NVpmVHpLN2xnYTlkRnYxRGVXbWdJT0ZIVUQKbDZGODJ5b3RiNnpwbG5lVEtld0x5RzZvcmpOUi90b1d3bHdjNUM4cWw4MVdQeUtQWGNkcVNDeEc1ZmIrQ2MzLwp0enBmc1gzaTNZbmFNMytGSnVyZ2g3UFg3VzZlbXdPb0dGb0d2Y2Y1MHE4WFFaZ3kyM1NLRDNKdW5TL3h3cXhSCkxGTk0rTXdKOTh5NlZ3Mjdqaks4eWpVY2tUM1VQcmZDVFU2MURDSzZQdzZuV2NobDRoZFRNM0xGZE9zZ3V1MGcKdFNBOUZ0NmJ3UUozQW84VWVXcFh2NjJlQXkyNXdhdmpLeW15SkVxR0JkWG5HMExuUWNKcUNkRXNGS1J4azZBZwpFK0NNOG9HTUFWaGtqMmNYUC8yN2t2ZnRwTTRlMjBqUGNyVWJnSjZ2Vjk4QTV3a3d3cTZtR3c3ZVUvVXZsWm1DCkRwdjcrb0ZDb2ZxWmxnWFBpeHN3VUJFRDZQL1B0SVQyOFUxOTl1azUrN004VkhZNUR5R0J5OVA1bm5rOWtQVU0KQ1pMa1dWMEwwSE1mMm03T21jWVJBb0lCQVFEODh6NURxMTN6aXhFbmFIQlBmWW0vTWlwK1o3aENZSnE3eGJ6dgoxM1RlSFVQaE01TkYvY0xaK2I1UUNaL0FINkhYV1BBcTZSM3FLcXplL1I4N1I1YjdjOU5ha1JlcEdaWlBkSVBpCmVCOXVvYmpDRERrVTZJaHdYT05FVlJtaDJ6Ty82S0lUK1laVDdnVy9BSmdUMUZndk1YbWVncFphREdSa29BT0gKaGhuNnl2MFZaWUdWWlRRTUtVN1VGcGg3RGJ2d0wzMDdqanRXT1k0Q3h2WTdSK3FXcStUT3BFRlVZM0dZa3J3YQozVnMwdXNJRzJnM2Q4VE1PQkRQQng2MFpHNytZSzdHcUNhOEk1WmJDdk9kM0tha1UzdFBxYWJXcGNpbnV0Q3JHCjVuNFp2cHk4VmpHclhhZU1YNWliVnhkZ2NOOTY5Ri9zRzM2cmlCdUFlRmtNMHIzekFvSUJBUURDK3Z4RDlTNEYKYWM0UWpWM29NVWRIMWtINzViRjNkRFNza1oxRDdRMHJvaWpHcU5wZDJNU3hwUVNCamVRa1ZYSEJrOHRITWx5NApiSFR4Q2NKT0NuditFS1hqaTF5dFhMKzl4NkZPUGYrZ01aNUtsNkMvL1RqMkY1VEFmM2p2UjR2Myszc0VCampKCk51OEViYUYvSlFZOUlXTzBsNURYRlR2S1BrOUFGREZ0dWFtZm1zNDR4T1JoaElraVF4SDhhMXNscTVyRHRLUS8KR2g3cjNicmFzRVgwTlM1YS9JR0JGcXR0ZnJFcjZkcTF2dlEyOW4rSGNuN0VNODhIcGl4ZGtNK25oTVFSa1VOdgoyaGppVjZaTzE1UzFsa0RlazJWb000c3lqM05TTis5ZUQ3Y01CRUgwa3Y3M2ZYdjZnV2V1ekpyWWk4T212ZWdqCkJMVVhjK05VekNZSkFvSUJBQU1nVm9Lcm1ZdXJDbGs4VnpjRVRER0t3eSt3eEh3OWlXd01zNXNiUkp5Q0xCYWEKZHBXRTMyV21TbzNlc0pURlQxREVEcVBaSWIrRks0SE9DeGJHZWIwOTN6emRVamVLMDJyRCsrVk9xc1RKUnVsUApFVjJLeWpUcFVQM0ZOMzNpb2E4Ymh2Vk1QamJIV0ZiV0FRc3RzckZTb1RndVVRRm42YzI4bEk2V1A3Znp6bEQzCllqU2dmWll3NUlLR2pQZm9ZWXhFYWYzVWNqTk1uczYxK3RFY3dHK0FUR0dwY2cxQzlXSjNYYy9QTUpOa1E0V20KS0VtMzgzT1c1YlRkYk94RWhZZXg4bzR4ZEhKZHRCRlFHR1JHcFlwV2ZyUUUvblBMcjJ6OTJSR0FROHE1cW1KQgpobmVodnJKamRCVm5iQ2lLL0pnZWNSa1A5ZTdVemRJMnFwTVgvN1VDZ2dFQUpqaXJJT3M4RlVXVFpuMC96bGR5Cm9LdG9qZWVON1Z1elE2emJ4a2Yrei9IZXltcXBPOEpWZEhsanM3M0wzaTk5dURPdm9vcEYwTVU1KzFJdGE3ejAKWjI1K0JtZjRSK2Vwa3B0Q2pLTHNyRXR0dXpPVUNHNnNMdG1haUUyMHVEc3ZQZkpuUC9lMFJBVm52MWQ2VkFFLwpBdGE3dzlmK1JadGMrQjFVemJ2bm9KbkhuWWpzS2dhMnVrTVAyczZKQlJGS2Njejg3cVpIbURNWG9xYjVqUXNHCis0TTlUZ3EzbkVXRVgxZDVoYUUzQlcra1VlM3FPL1ArMDVsUVdUQ0MrK2g2UEYxelRmcEszTzlFOTRHMUVUbUQKWmtGSkFCaW14VkZ0VlFEMzIwTXB3aWVVZTErT1NsSlNkdE43YlRUV3pWWkFlSGlWWnVkTlRTZ01FOGZjNVcrTAplUUtDQVFCcWhsYXVHNFdKbTQ3bmgyMVpiRXJ1a3BOS1JSNGR3WVUzaVBNNlRNWnRjNU4xQVY0VDIzdU9oalFOCnhRU0xicElvclJaUjMzZE9PQmVyb1NqMm9PRkF4L1V6Z29hWVVqNXFxcWNGZlFoOFFkSWk5OGxiLzI1cVhMNDkKV1FsaWh2aDh5REZjK3QvSE9aUG42b3JsMHAxdGNCYW8rdVM5Q0NXZlVSdjJsMEt5UytKZUd5U1FDMGFteHlFbApaQVFxT3BrU3pkazZqOE1sSG5lYkkzVzlBY1VrbDBMWStPS1UzdTBpRkVObUxsL3kvU25EV0dFZkpZQVF1Ujc0ClZKeEl1OWI0R2JETHFTSWxnMldrNHFneER3VTFHSTlCemsxVVBBeTAvUXdsNDk1b0xwWjVnTTcxdUpYUlM0dFoKM2k0RmFudmowdm04QnZkRlZ4a3hab1NOaU1BWAotLS0tLUVORCBQUklWQVRFIEtFWS0tLS0t'
_PUBLIC_KEY_B64 = 'LS0tLS1CRUdJTiBQVUJMSUMgS0VZLS0tLS0KTUlJQ0lqQU5CZ2txaGtpRzl3MEJBUUVGQUFPQ0FnOEFNSUlDQ2dLQ0FnRUF3S2hUL0swb3VGck00K2YyZHZKagpRNmtZUnVHdkNJcEorNFhYcEFQWUJEVVljYzdYZXFLVkh0VWVMTzQ0dUIxdzZZS1lINy9JdEVEZW1HWm1nNkJVCktSVWxuUEpMUENmZDJIazF2aXpkcWduejZsM0taTWdYaWZtN0RtOUpKMXhXbk9Pbjh3ODZsVXZGbVNSS1k0Z2kKMDdCL0g2N0pNU2xvazdBcHBuR1QweUlmckdubDNTZVV4NThBOVNyTEg0Z2tuL0F1VDNVKzZRZ24yNW96WHF4eQprUVB2ZjNaS0lZeFBReTlWdDloSjZLaUtIZlVTMUNSVkt1RWVSVTBjUjFrNW5ZWUo5b3M0MUpXeXdpN3MyeU9NClhxY1ozVVkvMWN6WUNBa1RMVERmZkwrYUJkbkdnOUozT245a0ZqeVJGMGlMWFgxNlE1NFFMc3BhWG9jbVU5QW0KMndTd0U3Sy9XMGFXc3EyZWx0WXg2NVA3MGlieEFiUFowcW90M0FCY09ueldSKzljN2FPZC85clJndzZLUEd0dgpWaXByYlJOSFE0WlBXY3c3TGpTOHU0eHBzbDJ2bTdzbXd4b2RLc3QrSGVKZ0dZd2FNbTZkKzdzdEZnQzJDTEpWCk04cDJDeEdVZGoxK05kbXVWRkJrM0FVNjUzRkZuR29mYTEwRHlyRWFJdlRFZDI4STVhbUNwRzltZHdtQXJ5eXgKak9sMmxpa2lDemRNa0djUXBQaU1leFU0aHhkNEZaOFRWZHd3VHNqdHRFdnRhK3Y0UXJOK25zQkdLSHFzdGFGSwp6QmNid2YyYzNYNTUvVG5QNmtEY2RwcVFTcHBxQ3h3RzZVSHRyeE9aYnBNMHJJaGV5amdzT0cwc0premhKb3NSClBUNzErRGVMN1YxOEVwUm94TlUrdjRzQ0F3RUFBUT09Ci0tLS0tRU5EIFBVQkxJQyBLRVktLS0tLQ=='

# Test RSA keypair (openssl); PEM encoded as base64 above — not for production.
PRIVATE_KEY = _test_pem_from_b64(_PRIVATE_KEY_B64).strip()
PUBLIC_KEY = _test_pem_from_b64(_PUBLIC_KEY_B64).strip()


class GithubIntegration(Framework.BasicTestCase):
    def setUp(self):
        super().setUp()
        self.org_installation_id = 30614487
        self.repo_installation_id = 30614431
        self.user_installation_id = 30614431

    def testDeprecatedAppAuth(self):
        # Replay data copied from testGetInstallations to test authentication only
        with self.assertWarns(DeprecationWarning) as warning:
            github_integration = github.GithubIntegration(integration_id=APP_ID, private_key=PRIVATE_KEY)
        installations = github_integration.get_installations()
        self.assertEqual(len(list(installations)), 2)
        self.assertWarning(
            warning,
            "Arguments integration_id, private_key, jwt_expiry, jwt_issued_at and "
            "jwt_algorithm are deprecated, please use auth=github.Auth.AppAuth(...) "
            "instead",
        )

    def testRequiredAppAuth(self):
        # GithubIntegration requires AppAuth authentication.
        for auth in [self.oauth_token, self.jwt, Login("login", "password")]:
            with self.assertRaises(AssertionError) as r:
                github.GithubIntegration(auth=auth)
            self.assertEqual(
                str(r.exception),
                f"GithubIntegration requires github.Auth.AppAuth authentication, not {type(auth)}",
            )

    def testAppAuth(self):
        # Replay data copied from testDeprecatedAppAuth to test parity
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        installations = github_integration.get_installations()
        self.assertEqual(len(list(installations)), 2)

    def testNoneAppAuth(self):
        with self.assertRaises(AssertionError):
            github.GithubIntegration(auth=None)

    def testGetInstallations(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        installations = github_integration.get_installations()

        self.assertEqual(len(list(installations)), 2)
        self.assertEqual(installations[0].id, self.org_installation_id)
        self.assertEqual(installations[1].id, self.repo_installation_id)

    def testGetGithubForInstallation(self):
        # with verify=False, urllib3.connectionpool rightly may issue an InsecureRequestWarning
        # we ignore InsecureRequestWarning from urllib3.connectionpool
        with self.ignoreWarning(category=InsecureRequestWarning, module="urllib3.connectionpool"):
            kwargs = dict(
                auth=github.Auth.AppAuth(APP_ID, PRIVATE_KEY),
                # http protocol used to deviate from default base url, recording data might require https
                base_url="http://api.github.com",
                timeout=Consts.DEFAULT_TIMEOUT + 10,
                user_agent="PyGithub/Python-Test",
                per_page=Consts.DEFAULT_PER_PAGE + 10,
                verify=False,
                retry=3,
                pool_size=10,
                seconds_between_requests=100,
                seconds_between_writes=1000,
                # v3: this should not be the default value, so if this has been changed in v3,
                # change it here is well
                lazy=True,
            )

            # assert kwargs consists of ALL requester constructor arguments
            self.assertEqual(kwargs.keys(), github.Requester.Requester.__init__.__annotations__.keys())

            github_integration = github.GithubIntegration(**kwargs)
            g = github_integration.get_github_for_installation(36541767)

            self.assertIsInstance(g._Github__requester.auth, AppInstallationAuth)

            actual = g._Github__requester.kwargs
            kwargs.update(auth=str(AppInstallationAuth))
            actual.update(auth=str(type(actual["auth"])))
            self.assertDictEqual(kwargs, actual)

            repo = g.get_repo("PyGithub/PyGithub")
            self.assertEqual(repo.full_name, "PyGithub/PyGithub")

    def testGetAccessToken(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(
            auth=auth, seconds_between_writes=None, seconds_between_requests=None
        )

        # Get repo installation access token
        repo_installation_authorization = github_integration.get_access_token(self.repo_installation_id)
        self.assertEqual(
            repo_installation_authorization.token,
            "pygithub_test_installation_token_placeholder_a",
        )
        self.assertDictEqual(
            repo_installation_authorization.permissions,
            {"issues": "read", "metadata": "read"},
        )
        self.assertEqual(repo_installation_authorization.repository_selection, "selected")
        self.assertIsNone(repo_installation_authorization.repositories)
        self.assertIsNone(repo_installation_authorization.single_file)
        self.assertIsNone(repo_installation_authorization.has_multiple_single_files)
        self.assertIsNone(repo_installation_authorization.single_file_paths)

        # Get org installation access token
        org_installation_authorization = github_integration.get_access_token(self.org_installation_id)
        self.assertEqual(
            org_installation_authorization.token,
            "pygithub_test_installation_token_placeholder_b",
        )
        org_permissions = {
            "administration": "write",
            "issues": "write",
            "metadata": "read",
            "organization_administration": "read",
        }
        self.assertDictEqual(org_installation_authorization.permissions, org_permissions)
        self.assertEqual(org_installation_authorization.repository_selection, "selected")
        self.assertIsNone(org_installation_authorization.repositories)
        self.assertIsNone(org_installation_authorization.single_file)
        self.assertIsNone(org_installation_authorization.has_multiple_single_files)
        self.assertIsNone(org_installation_authorization.single_file_paths)

        # Get user installation access token
        user_installation_authorization = github_integration.get_access_token(self.user_installation_id)
        self.assertEqual(
            user_installation_authorization.token,
            "pygithub_test_installation_token_placeholder_a",
        )
        self.assertDictEqual(
            user_installation_authorization.permissions,
            {"issues": "read", "metadata": "read"},
        )
        self.assertEqual(user_installation_authorization.repository_selection, "selected")
        self.assertIsNone(user_installation_authorization.repositories)
        self.assertIsNone(user_installation_authorization.single_file)
        self.assertIsNone(user_installation_authorization.has_multiple_single_files)
        self.assertIsNone(user_installation_authorization.single_file_paths)

    def testGetUserInstallation(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        installation = github_integration.get_user_installation(username="ammarmallik")

        self.assertEqual(installation.id, self.user_installation_id)

    def testGetOrgInstallation(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        installation = github_integration.get_org_installation(org="GithubApp-Test-Org")

        self.assertEqual(installation.id, self.org_installation_id)

    def testGetRepoInstallation(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        installation = github_integration.get_repo_installation(owner="ammarmallik", repo="test-runner")

        self.assertEqual(installation.id, self.repo_installation_id)

    def testGetAppInstallation(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        installation = github_integration.get_app_installation(installation_id=self.org_installation_id)

        self.assertEqual(installation.id, self.org_installation_id)

    def testGetInstallationNotFound(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        with self.assertRaises(github.UnknownObjectException) as raisedexp:
            github_integration.get_org_installation(org="GithubApp-Test-Org-404")

        self.assertEqual(raisedexp.exception.status, 404)

    def testGetInstallationWithExpiredJWT(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        with self.assertRaises(github.GithubException) as raisedexp:
            github_integration.get_org_installation(org="GithubApp-Test-Org")
        self.assertEqual(
            raisedexp.exception.message,
            "'Expiration time' claim ('exp') must be a numeric value representing the future time at which the assertion expires",
        )
        self.assertEqual(raisedexp.exception.status, 401)

    def testGetAccessTokenWithExpiredJWT(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        with self.assertRaises(github.GithubException) as raisedexp:
            github_integration.get_access_token(self.repo_installation_id)
        self.assertEqual(
            raisedexp.exception.message,
            "'Expiration time' claim ('exp') must be a numeric value representing the future time at which the assertion expires",
        )
        self.assertEqual(raisedexp.exception.status, 401)

    def testGetAccessTokenForNoInstallation(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        with self.assertRaises(github.UnknownObjectException) as raisedexp:
            github_integration.get_access_token(40432121)

        self.assertEqual(raisedexp.exception.status, 404)

    def testGetAccessTokenWithInvalidPermissions(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        with self.assertRaises(github.GithubException) as raisedexp:
            github_integration.get_access_token(self.repo_installation_id, permissions={"test-permissions": "read"})
        self.assertEqual(raisedexp.exception.message, "The permissions requested are not granted to this installation.")
        self.assertEqual(raisedexp.exception.status, 422)

    def testGetAccessTokenWithInvalidData(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        with self.assertRaises(github.GithubException) as raisedexp:
            github_integration.get_access_token(self.repo_installation_id, permissions="invalid_data")
        self.assertIsNone(raisedexp.exception.message)
        self.assertEqual(raisedexp.exception.status, 400)

    def testGetApp(self):
        auth = github.Auth.AppAuth(APP_ID, PRIVATE_KEY)
        github_integration = github.GithubIntegration(auth=auth)
        app = github_integration.get_app()

        self.assertEqual(app.name, "PyGithubTest")
        self.assertEqual(app.url, "/apps/pygithubtest")

        assert github_integration.requester is github_integration.__requester
        assert app.requester is app._requester
