# /// script
# requires-python = ">=3.8"
# dependencies = [
#   "requests",
# ]
# ///

from typing import Dict

from ...models import (
    APIKeyType,
    Result,
)
from ..api import API


class Organizations(API):
    """
    Organizations API for managing organization records and related operations.

    This class provides methods to retrieve, create, update, and delete organizations, as well as get organization totals for locations and devices.
    Supports searching by ID, domain, and name, and includes hierarchical organization management.

    Reference:
        https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations
    """
    def get_organizations(
        self,
        organization_id: int = None,
        domain_name: str = None,
        name: str = None,
        admin_id: str = None,
        staff_id: str = None,
    ) -> Result:
        """
        Retrieve organizations information.

        Args:
            organization_id: Specific organization ID to get information about
            domain_name: Exact domain name to search for
            name: First characters of organization name to search for
            admin_id: Get the result as called by this admin user
            staff_id: Get the result as called by this staff user

        Returns:
            Result: API response with organizations data

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Get%20Organizations
        """
        params = {
            "organizationId": organization_id,
            "domainName": domain_name,
            "name": name,
            "adminId": admin_id,
            "staffId": staff_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            "/espapi/admin/json/organizations",
            ep_params=params,
            ep_headers=headers,
        )
        return result

    def create_organization(
        self,
        organization_data: Dict,
        parent_organization_id: int = None,
    ) -> Result:
        """
        Create an organization.

        Organizations can be created inside other organizations by users with
        "organization administrator" permission in the parent organization.
        Users with both "access all" and "organization administrator" permissions
        can create top level organizations.

        Args:
            organization_data: Organization data as JSON object with 'organization' key
            parent_organization_id: Parent organization ID where sub-organization will be created

        Returns:
            Result: API response with organizationId

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Create%20an%20Organization
        """
        params = {
            "organizationId": parent_organization_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.post(
            "/espapi/admin/json/organizations",
            ep_params=params,
            ep_json=organization_data if organization_data else None,
            ep_headers=headers,
        )
        return result

    def edit_organization(
        self,
        organization_id: int,
        organization_data: Dict,
    ) -> Result:
        """
        Update an organization.

        Args:
            organization_id: Organization ID to update
            organization_data: Organization data as JSON object with 'organization' key

        Returns:
            Result: API response confirming update

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Update%20Organization
        """
        params = {
            "organizationId": organization_id,
        }
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.put(
            "/espapi/admin/json/organizations",
            ep_params=params,
            ep_json=organization_data if organization_data else None,
            ep_headers=headers,
        )
        return result

    def delete_organization(
        self,
        organization_id: int,
    ) -> Result:
        """
        Delete an organization.

        Args:
            organization_id: Organization ID to delete

        Returns:
            Result: API response confirming deletion

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Delete%20Organization
        """
        params = {
            "organizationId": organization_id,
        }
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            "/espapi/admin/json/organizations",
            ep_params=params,
            ep_headers=headers,
        )
        return result

    def get_organization_totals(
        self,
        organization_id: int,
        locations: bool = None,
        user_devices: bool = None,
    ) -> Result:
        """
        Get total numbers of locations and devices in the organization.

        Totals returned:
        - locationsCount: Total number of locations
        - organizationDevices: Number of active and inactive devices

        Args:
            organization_id: Organization ID
            locations: Return total number of locations
            user_devices: Return number of devices

        Returns:
            Result: API response with totals data

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Users-and-Locations/operation/Get%20Organization%20Totals
        """
        params = {
            "locations": locations,
            "userDevices": user_devices,
        }
        params = {k: v for k, v in params.items() if v is not None}
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/totals",
            ep_params=params,
            ep_headers=headers,
        )
        return result

    def get_brands(
        self,
    ) -> Result:
        """
        Get all supported brands.

        Available only to administrators with `access all` privilege.

        Returns:
            Result: API response with brands data

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Get%20Brands
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            "/espapi/admin/json/brands",
            ep_headers=headers,
        )
        return result

    def add_brand(
        self,
        name: str,
    ) -> Result:
        """
        Add Brand.

        Create a new brand. Available only to administrators with the
        `system configuration` privilege. The new brand name can take up to
        15 minutes to become available.

        Args:
            name: Brand name, lower case `a-z` letters only (required)

        Returns:
            Result: API response confirming the brand was created

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Add%20Brands
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.post(
            "/espapi/admin/json/brands",
            ep_params={"name": name},
            ep_headers=headers,
        )
        return result

    def get_staff(
        self,
        organization_id: int,
        parents: bool = None,
    ) -> Result:
        """
        Get Staff.

        Get the staff users of an organization.

        Args:
            organization_id: Organization ID to get staff from (required)
            parents: Also get staff from parent organizations

        Returns:
            Result: API response with a `users` list

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Administrators/operation/Get%20Staff
        """
        params = {"parents": parents}
        params = {k: v for k, v in params.items() if v is not None}
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/staff",
            ep_params=params if params else None,
            ep_headers=headers,
        )
        return result

    def add_staff(
        self,
        organization_id: int,
        user_id: int,
        role_name: str = None,
        brand: str = None,
    ) -> Result:
        """
        Add Staff.

        Add a user to the staff of an organization.

        Args:
            organization_id: Organization ID (required)
            user_id: Staff user ID to add to this organization (required)
            role_name: Staff role name
            brand: Notification brand

        Returns:
            Result: API response confirming the user was added

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Administrators/operation/Add%20Staff
        """
        params = {
            "userId": user_id,
            "roleName": role_name,
            "brand": brand,
        }
        params = {k: v for k, v in params.items() if v is not None}
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.put(
            f"/espapi/admin/json/organizations/{organization_id}/staff",
            ep_params=params,
            ep_headers=headers,
        )
        return result

    def remove_staff(
        self,
        organization_id: int,
        user_id: int,
    ) -> Result:
        """
        Remove Staff.

        Remove a user from the staff of an organization.

        Args:
            organization_id: Organization ID (required)
            user_id: Staff user ID to remove from this organization (required)

        Returns:
            Result: API response confirming the user was removed

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Administrators/operation/Remove%20Staff
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            f"/espapi/admin/json/organizations/{organization_id}/staff",
            ep_params={"userId": user_id},
            ep_headers=headers,
        )
        return result

    def upload_notification_template(
        self,
        name: str,
        brand: str,
        lang: str,
        template: str,
    ) -> Result:
        """
        Upload Notification Template.

        Upload a new notification template, or replace an existing one. Available
        only to administrators with system configuration access. The LZ4-compressed
        template text must not exceed 60,000 bytes.

        Args:
            name: Template name with a relative path, like `bots/report.vm` (required)
            brand: Template brand (required)
            lang: Template language (required)
            template: Template text (required)

        Returns:
            Result: API response confirming the upload

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Notifications/operation/Upload%20Notification%20Template
        """
        params = {
            "name": name,
            "brand": brand,
            "lang": lang,
        }
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        headers["Content-Type"] = "text/plain"
        result: Result = self.adapter.post(
            "/espapi/admin/json/notificationTemplates",
            ep_params=params,
            ep_data=template.encode("utf-8"),
            ep_headers=headers,
        )
        return result

    def get_notification_templates(
        self,
    ) -> Result:
        """
        Get Notification Templates.

        Get the list of all uploaded notification templates, without their content.
        Available only to administrators with system configuration access.

        Returns:
            Result: API response with a list of templates, each with `name`,
            `brand`, `lang` and `originalSize`

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Notifications/operation/Get%20Notification%20Templates
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            "/espapi/admin/json/notificationTemplates",
            ep_headers=headers,
        )
        return result

    def delete_notification_template(
        self,
        name: str,
        brand: str,
        lang: str,
    ) -> Result:
        """
        Delete Notification Template.

        Delete an uploaded notification template. Available only to administrators
        with system configuration access.

        Args:
            name: Template name with a relative path, like `bots/report.vm` (required)
            brand: Template brand (required)
            lang: Template language (required)

        Returns:
            Result: API response confirming the deletion

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Notifications/operation/Delete%20Notification%20Template
        """
        params = {
            "name": name,
            "brand": brand,
            "lang": lang,
        }
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            "/espapi/admin/json/notificationTemplates",
            ep_params=params,
            ep_headers=headers,
        )
        return result

    def get_organization_objects(
        self,
        organization_id: int,
    ) -> Result:
        """
        Retrieve all large objects and small properties by the organization.

        Anyone can call it. Private records are returned only for administrators.

        Args:
            organization_id: Organization ID

        Returns:
            Result: API response with organization objects data

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/List%20Objects%20and%20Properties
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/objects",
            ep_headers=headers,
        )
        return result

    def set_organization_properties(
        self,
        organization_id: int,
        organization_objects: Dict,
    ) -> Result:
        """
        Update organization property values.

        Only administrator can call it.

        Args:
            organization_id: Organization ID
            organization_objects: Organization objects data as JSON object with 'organizationObjects' key

        Returns:
            Result: API response confirming update

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Set%20Properties
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.post(
            f"/espapi/admin/json/organizations/{organization_id}/objects",
            ep_json=organization_objects if organization_objects else None,
            ep_headers=headers,
        )
        return result

    def get_organization_object(
        self,
        organization_id: int,
        object_name: str,
    ) -> Result:
        """
        Return the previously uploaded object content.

        Private objects content is available only for organization administrators.
        Public objects content is available for any user.

        Args:
            organization_id: Organization ID
            object_name: Object name

        Returns:
            Result: API response with object content

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Get%20Object%20Content
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/objects/{object_name}",
            ep_headers=headers,
        )
        return result

    def upload_organization_object(
        self,
        organization_id: int,
        object_name: str,
        object_data: bytes,
        content_type: str,
        private: bool = None,
    ) -> Result:
        """
        Upload a large binary or text object like images, videos and email templates for an organization.

        This API is only available to organization administrators or organization bots.

        The `Content-Type` header must be like `video/*`, `image/*`, `text/plain`, `application/octet-stream` or `application/json`.

        Args:
            organization_id: Organization ID
            object_name: Object name
            object_data: Binary data of the object
            content_type: Content type (e.g., 'image/png', 'video/mp4')
            private: Set to true, if the object is private

        Returns:
            Result: API response confirming upload

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Upload%20Large%20Object
        """
        params = {}
        if private is not None:
            params["private"] = private
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        headers["Content-Type"] = content_type
        result: Result = self.adapter.put(
            f"/espapi/admin/json/organizations/{organization_id}/objects/{object_name}",
            ep_params=params if params else None,
            ep_data=object_data,
            ep_headers=headers,
        )
        return result

    def delete_organization_object(
        self,
        organization_id: int,
        object_name: str,
    ) -> Result:
        """
        Delete an organization object.

        Args:
            organization_id: Organization ID
            object_name: Object name

        Returns:
            Result: API response confirming deletion

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Delete%20Object
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            f"/espapi/admin/json/organizations/{organization_id}/objects/{object_name}",
            ep_headers=headers,
        )
        return result

    def get_ehr_facilities(
        self,
        organization_id: int,
    ) -> Result:
        """
        Return a list of partners facilities mapped to sub-organizations.

        Available for organization editors.

        Args:
            organization_id: Parent organization ID

        Returns:
            Result: API response with EHR facilities data

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/EHR/operation/Get%20EHR%20Facilities
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/ehrFacilities",
            ep_headers=headers,
        )
        return result

    def set_ehr_locations_filter(
        self,
        organization_id: int,
        application_id: int,
        facility_id: str,
        location_filter: Dict,
    ) -> Result:
        """
        Update a filter so Care Daily will only monitor a subset of rooms within each facility.

        Available for organization editors.

        Args:
            organization_id: Sub-organization ID
            application_id: Partner's application ID
            facility_id: Partner's facility ID
            location_filter: Location filter data as JSON object with 'locationFilter' key

        Returns:
            Result: API response confirming update

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/EHR/operation/Set%20EHR%20Locations%20Filter
        """
        params = {
            "applicationId": application_id,
            "facilityId": facility_id,
        }
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.put(
            f"/espapi/admin/json/organizations/{organization_id}/ehrFacilities",
            ep_params=params,
            ep_json=location_filter if location_filter else None,
            ep_headers=headers,
        )
        return result

    def delete_ehr_facility(
        self,
        organization_id: int,
        application_id: int = None,
        facility_id: str = None,
    ) -> Result:
        """
        Delete an EHR facility mapping.

        Args:
            organization_id: Sub-organization ID
            application_id: Partner's application ID (optional)
            facility_id: Partner's facility ID (optional)

        Returns:
            Result: API response confirming deletion

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/EHR/operation/Delete%20EHR%20Facility
        """
        params = {}
        if application_id is not None:
            params["applicationId"] = application_id
        if facility_id is not None:
            params["facilityId"] = facility_id
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            f"/espapi/admin/json/organizations/{organization_id}/ehrFacilities",
            ep_params=params if params else None,
            ep_headers=headers,
        )
        return result

    def test_organization_notifications(
        self,
        organization_id: int,
        notification_data: Dict,
    ) -> Result:
        """
        Request to generate possible common notifications including emails, SMS, push notifications.
        The API will return all notification texts in a zip archive.

        Args:
            organization_id: Organization ID
            notification_data: Notification test data as JSON object with optional keys:
                - brand: Brand to overwrite the organization's brand
                - template: Test the specific notification template
                - language: Generate notifications in specific language
                - model: Notification template parameters key/value string map

        Returns:
            Result: API response with ZIP archive

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Test%20notifications
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.post(
            f"/espapi/admin/json/organizations/{organization_id}/notifications",
            ep_json=notification_data if notification_data else None,
            ep_headers=headers,
        )
        return result

    def get_organization_surveys(
        self,
        organization_id: int,
        status: int = None,
    ) -> Result:
        """
        Get Organization Surveys.

        Return a list of surveys available for an organization or parent organizations.

        Args:
            organization_id: Organization ID
            status: Survey status filter (0 - inactive, 1 - active, 2 - closed)

        Returns:
            Result: API response with surveys data

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Surveys/operation/Get%20Organization%20Surveys
        """
        params = {
            "status": status,
        }
        params = {k: v for k, v in params.items() if v is not None}
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/surveys",
            ep_params=params if params else None,
            ep_headers=headers,
        )
        return result

    def get_organization_survey_questions(
        self,
        organization_id: int,
        survey_key: str,
    ) -> Result:
        """
        Get Organization Survey Questions.

        Return specific survey details, sections, and questions.

        Args:
            organization_id: Organization ID
            survey_key: Survey Key

        Returns:
            Result: API response with survey details

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Surveys/operation/Get%20Organization%20Survey%20Questions
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/surveys/{survey_key}",
            ep_headers=headers,
        )
        return result

    def create_organization_survey(
        self,
        organization_id: int,
        survey_data: Dict,
    ) -> Result:
        """
        Create Organization Survey.

        Create a new survey for an organization.

        Args:
            organization_id: Organization ID
            survey_data: Survey data dictionary containing:
                - surveyKey: Unique Survey Key (required)
                - title: Title (required)
                - sections: Survey sections (required)
                - status: Survey status (0 - inactive, 1 - active)
                - description: Description
                - instructions: Answer Instructions
                - pagination: Pagination flag to display survey in UI by pages
                - minAnswerFrequency: How often the same user can answer the survey in days
                - notifyCompletion: Send notification to a user after completing the survey

        Returns:
            Result: API response confirming survey creation

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Surveys/operation/Create%20Organization%20Survey
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.post(
            f"/espapi/admin/json/organizations/{organization_id}/surveys",
            ep_json=survey_data,
            ep_headers=headers,
        )
        return result

    def update_organization_survey(
        self,
        organization_id: int,
        survey_key: str,
        survey_data: Dict,
    ) -> Result:
        """
        Update Organization Survey.

        Update an existing survey for an organization.

        All fields in the update request are optional, so just one survey attribute can be
        modified (e.g. status or title or specific questions) without providing the whole structure.

        - Survey-level attributes (status, title, description, etc.) can be fully updated.
        - Section attributes (title, orderNum, description) can be fully updated.
        - New sections can be added and existing sections can be removed.
        - All question attributes can be modified (except questionKey which identifies the question).
        - To move a question to a different section, include the question's questionKey in the target section's questions array.
        - New questions can be added.
        - A question can be marked as deleted by setting the deleted flag. If the survey has been answered before,
          the deleted question will be hidden from future answers, but will be returned in answers history.

        Args:
            organization_id: Organization ID
            survey_key: Survey Key
            survey_data: Survey data dictionary with optional fields:
                - status: Survey status (0 - inactive, 1 - active, 2 - closed)
                - title: Title
                - description: Description
                - instructions: Answer Instructions
                - pagination: Pagination flag
                - minAnswerFrequency: How often the same user can answer the survey in days
                - notifyCompletion: Send notification to a user after completing the survey
                - sections: Survey sections array

        Returns:
            Result: API response confirming survey update

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Surveys/operation/Update%20Organization%20Survey
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.put(
            f"/espapi/admin/json/organizations/{organization_id}/surveys/{survey_key}",
            ep_json=survey_data,
            ep_headers=headers,
        )
        return result

    def delete_organization_survey(
        self,
        organization_id: int,
        survey_key: str,
    ) -> Result:
        """
        Delete Organization Survey.

        Delete an organization survey.

        If any user has answered this survey, the survey's status will be set as deleted.
        Otherwise the survey will be removed.

        Args:
            organization_id: Organization ID
            survey_key: Survey Key

        Returns:
            Result: API response confirming survey deletion

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Surveys/operation/Delete%20Organization%20Survey
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            f"/espapi/admin/json/organizations/{organization_id}/surveys/{survey_key}",
            ep_headers=headers,
        )
        return result

    def put_organization_secret(
        self,
        organization_id: int,
        secret_name: str,
        secret_value: str,
    ) -> Result:
        """
        Put an Organization Secret.

        Store an encrypted secret value for the organization.

        Args:
            organization_id: Organization ID
            secret_name: Secret name (max 50 characters)
            secret_value: Secret value to store

        Returns:
            Result: API response confirming the secret was stored

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Put%20Organization%20Secret
        """
        data = {
            "secretValue": secret_value,
        }
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.put(
            f"/espapi/admin/json/organizations/{organization_id}/secrets/{secret_name}",
            ep_json=data,
            ep_headers=headers,
        )
        return result

    def delete_organization_secret(
        self,
        organization_id: int,
        secret_name: str,
    ) -> Result:
        """
        Delete an Organization Secret.

        Args:
            organization_id: Organization ID
            secret_name: Secret name to delete

        Returns:
            Result: API response confirming the secret was deleted

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Delete%20Organization%20Secret
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.delete(
            f"/espapi/admin/json/organizations/{organization_id}/secrets/{secret_name}",
            ep_headers=headers,
        )
        return result

    def get_organization_secret_names(
        self,
        organization_id: int,
    ) -> Result:
        """
        Get Organization Secret Names.

        Retrieve the names of secrets stored for the organization.
        Secret values are never returned.

        Args:
            organization_id: Organization ID

        Returns:
            Result: API response with the list of secret names

        Reference:
            https://app.peoplepowerco.com/cloud/apidocs/admin.html#tag/Organizations/operation/Get%20Organization%20Secret%20Names
        """
        headers = self.adapter._get_headers(key_type=APIKeyType.USER, api_key=self.adapter._headers.get('ADMIN_KEY'))
        result: Result = self.adapter.get(
            f"/espapi/admin/json/organizations/{organization_id}/secrets",
            ep_headers=headers,
        )
        return result
