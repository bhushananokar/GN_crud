from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from collections import OrderedDict

class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'limit'
    max_page_size = 100
    
    def get_paginated_response(self, data):
        return Response(OrderedDict([
            ('success', True),
            ('data', OrderedDict([
                ('results', data),
                ('pagination', OrderedDict([
                    ('currentPage', self.page.number),
                    ('totalPages', self.page.paginator.num_pages),
                    ('totalItems', self.page.paginator.count),
                    ('itemsPerPage', self.page_size)
                ]))
            ]))
        ]))