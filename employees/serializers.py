from rest_framework import serializers

from .models import Role, User, EmploymentHistory

from companies.serializers import SimpleCompanySerializer

from projects.serializers import ProjectAssignmentReadSerializer


class RoleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Role

        fields = [
            "id",
            "name",
            "description",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class UserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=True
    )

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "password",
            "first_name",
            "last_name",
            "email",
            "mobile_number",
            "gender",
            "qualification",
            "is_active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        password = validated_data.pop("password")

        user = User.objects.create(
            **validated_data
        )

        user.set_password(password)

        user.save()

        return user

    def validate_mobile_number(self, value):

                 if not value.isdigit():
                     raise serializers.ValidationError(
                         "Mobile number must contain only digits."
                     )
             
                 if len(value) < 10:
                     raise serializers.ValidationError(
                         "Mobile number must contain at least 10 digits."
                     )
             
                 return value

  



class EmploymentHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = EmploymentHistory

        fields = [
            "id",
            "employee",
            "company",
            "role",
            "joining_date",
            "leaving_date",
            "is_current",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


    def validate(self, attrs):

                 joining_date = attrs.get(
                     "joining_date",
                     getattr(self.instance, "joining_date", None)
                 )
             
                 leaving_date = attrs.get(
                     "leaving_date",
                     getattr(self.instance, "leaving_date", None)
                 )
             
                 is_current = attrs.get(
                     "is_current",
                     getattr(self.instance, "is_current", None)
                 )
             
                 if leaving_date and leaving_date < joining_date:
                     raise serializers.ValidationError(
                         {
                             "leaving_date":
                             "Leaving date cannot be before joining date."
                         }
                     )
             
                 if is_current and leaving_date:
                     raise serializers.ValidationError(
                         {
                             "leaving_date":
                             "Current employment cannot have a leaving date."
                         }
                     )
             
                 if not is_current and not leaving_date:
                     raise serializers.ValidationError(
                         {
                             "leaving_date":
                             "Previous employment must have a leaving date."
                         }
                     )
             
                 return attrs



class SimpleUserSerializer(serializers.ModelSerializer):

    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "full_name",
            "email",
            "mobile_number",
            "gender",
            "qualification",
        ]

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip()  


class SimpleRoleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Role

        fields = [
            "id",
            "name",
        ]


class EmploymentHistoryReadSerializer(
    serializers.ModelSerializer
):

    company = SimpleCompanySerializer(
        read_only=True
    )

    role = SimpleRoleSerializer(
        read_only=True
    )

    class Meta:
        model = EmploymentHistory

        fields = [
            "id",
            "company",
            "role",
            "joining_date",
            "leaving_date",
            "is_current",
        ]



class EmployeeDetailsSerializer(
    serializers.ModelSerializer
):

    full_name = serializers.SerializerMethodField()

    current_employment = serializers.SerializerMethodField()

    previous_employments = serializers.SerializerMethodField()

    current_projects = serializers.SerializerMethodField()

    previous_projects = serializers.SerializerMethodField()

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "full_name",
            "email",
            "mobile_number",
            "gender",
            "qualification",
            "current_employment",
            "previous_employments",
            "current_projects",
            "previous_projects",
        ]

    def get_full_name(self, obj):
        return (
            f"{obj.first_name} "
            f"{obj.last_name}"
        ).strip()

    def get_current_employment(self, obj):

        employment = (
            obj.employment_history
            .filter(is_current=True)
            .select_related(
                "company",
                "role"
            )
            .first()
        )

        if not employment:
            return None

        return EmploymentHistoryReadSerializer(
            employment
        ).data

    def get_previous_employments(self, obj):

        employments = (
            obj.employment_history
            .filter(is_current=False)
            .select_related(
                "company",
                "role"
            )
            .order_by("-leaving_date")
        )

        return EmploymentHistoryReadSerializer(
            employments,
            many=True
        ).data

    def get_current_projects(self, obj):

        assignments = (
            obj.project_assignments
            .filter(is_current=True)
            .select_related("project")
        )

        return ProjectAssignmentReadSerializer(
            assignments,
            many=True
        ).data

    def get_previous_projects(self, obj):

        assignments = (
            obj.project_assignments
            .filter(is_current=False)
            .select_related("project")
            .order_by("-end_date")
        )

        return ProjectAssignmentReadSerializer(
            assignments,
            many=True
        ).data