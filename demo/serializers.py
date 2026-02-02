from rest_framework import serializers
from .models import Advertisement

class AdvertisementSerializer(serializers.ModelSerializer):
    
    # email = serializers.EmailField(write_only=True)
    price_display = serializers.SerializerMethodField()
    # expected_price = serializers.DecimalField(6,2,write_only=True)
    
    class Meta:
        model = Advertisement
        fields = "__all__"
        read_only_fields = ("is_approved", "created_at")
        # extra_kwargs = {
        #     "email": {"write_only": True},
        # }
        
    def get_price_display(self, obj):
        return f"$ {obj.expected_price}"
    
    
    def validate_expected_price(self, value):
        if value <= 100:
            raise serializers.ValidationError("Price is too low.")
        return value
    
    
    def validate_description(self, value):
        prohibited = ('fire','medicine','xyz')
        for word in prohibited:
            if word in value.lower():
                raise serializers.ValidationError("Prohibited item in description.")

        return value
    
    def validate_item(self, value):
        prohibited = ('fire','medicine','xyz')
        for word in prohibited:
            if word in value.lower():
                raise serializers.ValidationError("Prohibited item in description.")

        return value