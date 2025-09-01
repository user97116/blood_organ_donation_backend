from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import USER_TYPES, CustomUser, Profile, Donor

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "user_type"]


class ProfileSerializer(serializers.ModelSerializer):
    # Profile fields
    first_name = serializers.CharField(max_length=100)
    last_name = serializers.CharField(max_length=100)
    age = serializers.IntegerField()
    gender = serializers.ChoiceField(choices=[("male", "Male"), ("female", "Female")])
    weight = serializers.DecimalField(max_digits=5, decimal_places=2)
    height = serializers.DecimalField(max_digits=5, decimal_places=2)
    address = serializers.CharField()
    phone_number = serializers.CharField(max_length=15)
    city = serializers.CharField(max_length=100)
    state = serializers.CharField(max_length=100)

    class Meta:
        model = Profile
        fields = [
            "first_name",
            "last_name",
            "age",
            "gender",
            "weight",
            "height",
            "address",
            "phone_number",
            "city",
            "state",
        ]


class DonorSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()

    class Meta:
        model = Donor
        fields = "__all__"

    def create(self, validated_data):
        profile_data = validated_data.pop("profile")
        profile_serializer = ProfileSerializer(data=profile_data)
        profile_serializer.is_valid(raise_exception=True)
        profile = profile_serializer.save()
        donor = Donor.objects.create(profile=profile, **validated_data)
        return donor

    def update(self, instance, validated_data):
        profile_data = validated_data.pop("profile", None)
        if profile_data:
            profile_serializer = ProfileSerializer(instance.profile, data=profile_data)
            profile_serializer.is_valid(raise_exception=True)
            profile_serializer.save()
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


# Login & Logout
from rest_framework import serializers


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True)


# Register


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, style={"input_type": "password"})
    email = serializers.EmailField()
    user_type = serializers.ChoiceField(choices=USER_TYPES)  # Using USER_TYPES here
    profile = ProfileSerializer()  # Nested Profile fields

    def validate(self, data):
        # Check if username is unique
        if User.objects.filter(username=data["username"]).exists():
            raise serializers.ValidationError(
                {"username": "Username is already taken."}
            )

        # Check if email is unique
        if User.objects.filter(email=data["email"]).exists():
            raise serializers.ValidationError({"email": "Email is already registered."})

        return data

    def create(self, validated_data):
        # Remove the profile data from the validated data
        profile_data = validated_data.pop("profile")

        # Create the User instance with the user_type
        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
            email=validated_data["email"],
            user_type=validated_data["user_type"],  # Set the user_type
        )

        # Create the Profile instance for the user
        Profile.objects.create(
            user=user, **profile_data  # unpacking profile fields into the Profile model
        )

        # Returning the User instance
        return UserSerializer(user).data
