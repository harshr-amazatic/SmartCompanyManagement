from rest_framework import serializers

from .models import Project, ProjectAssignment

class ProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project

        fields = [
            "id",
            "name",
            "information",
            "company",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class ProjectAssignmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProjectAssignment

        fields = [
            "id",
            "employee",
            "project",
            "assigned_by",
            "start_date",
            "end_date",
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

                start_date = attrs.get(
                    "start_date",
                    getattr(self.instance, "start_date", None)
                )
            
                end_date = attrs.get(
                    "end_date",
                    getattr(self.instance, "end_date", None)
                )
            
                is_current = attrs.get(
                    "is_current",
                    getattr(self.instance, "is_current", None)
                )
            
                if end_date and end_date < start_date:
                    raise serializers.ValidationError(
                        {
                            "end_date":
                            "End date cannot be before start date."
                        }
                    )
            
                if is_current and end_date:
                    raise serializers.ValidationError(
                        {
                            "end_date":
                            "Current project assignment cannot have an end date."
                        }
                    )
            
                if not is_current and not end_date:
                    raise serializers.ValidationError(
                        {
                            "end_date":
                            "Previous project assignment must have an end date."
                        }
                    )
            
                return attrs




class SimpleProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project

        fields = [
            "id",
            "name",
        ]


class ProjectAssignmentReadSerializer(
    serializers.ModelSerializer
):

    project = SimpleProjectSerializer(
        read_only=True
    )

    class Meta:
        model = ProjectAssignment

        fields = [
            "id",
            "project",
            "start_date",
            "end_date",
            "is_current",
        ]