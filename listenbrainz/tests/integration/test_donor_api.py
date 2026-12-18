from unittest.mock import patch

from listenbrainz.tests.integration import IntegrationTestCase


class DonorAPITestCase(IntegrationTestCase):

    def test_recent_donors_invalid_count_and_offset(self):
        url = self.custom_url_for("donor_api_v1.recent_donors")

        for count in [0, -1, "abc"]:
            resp = self.client.get(url, query_string={"count": count})
            self.assert400(resp)

        for offset in [-1, "abc"]:
            resp = self.client.get(url, query_string={"offset": offset})
            self.assert400(resp)

    def test_biggest_donors_invalid_count_and_offset(self):
        url = self.custom_url_for("donor_api_v1.biggest_donors")

        for count in [0, -1, "abc"]:
            resp = self.client.get(url, query_string={"count": count})
            self.assert400(resp)

        for offset in [-1, "abc"]:
            resp = self.client.get(url, query_string={"offset": offset})
            self.assert400(resp)

    @patch("listenbrainz.webserver.views.donor_api.get_all_flairs")
    def test_all_flairs_without_metabrainz_uri(self, mock_get_all_flairs):
        self.app.config["SQLALCHEMY_METABRAINZ_URI"] = None
        resp = self.client.get(self.custom_url_for("donor_api_v1.all_flairs"))
        self.assert200(resp)
        self.assertEqual(resp.json, {})
        mock_get_all_flairs.assert_not_called()
