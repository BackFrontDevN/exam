from rest_framework import serializers

from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['transaction_id', 'user_id', 'amount', 'currency', 'timestamp']

    def validate_transaction_id(self, value):
        if not value:
            raise serializers.ValidationError('transaction_id не может быть пустым')
        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError('amount должен быть больше нуля')
        return value
