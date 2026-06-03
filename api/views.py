from django.db.models import Avg
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Transaction
from .serializers import TransactionSerializer


@api_view(['POST', 'DELETE'])
def transactions(request):
    if request.method == 'POST':
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'message': 'Получена транзакция', 'task_id': serializer.validated_data['transaction_id']},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        Transaction.objects.all().delete()
        return Response({'message': 'Транзакции были удалены.'}, status=status.HTTP_200_OK)


@api_view(['GET'])
def statistics(request):
    total_transactions = Transaction.objects.count()
    average_data = Transaction.objects.aggregate(average=Avg('amount'))
    average_transaction_amount = float(average_data['average'] or 0)
    top_transactions_qs = Transaction.objects.order_by('-amount')[:3]
    top_transactions = [
        {'transaction_id': tx.transaction_id, 'amount': float(tx.amount)}
        for tx in top_transactions_qs
    ]

    return Response(
        {
            'total_transactions': total_transactions,
            'average_transaction_amount': round(average_transaction_amount, 2),
            'top_transactions': top_transactions,
        }
    )
