from . import stock

class TableFormatter:
    def headings(self, headers):
        '''
        Something
        '''
        raise NotImplementedError()
    
    def row(self, rowdata):
        '''
        Something
        '''
        raise NotImplementedError()
    
class TextTableFormatter(TableFormatter):
    '''
    Emit a table in plain-text format
    '''
    def headings(self, headers):
        for h in headers:
            print(f'{h:>10s}', end=' ')
        print()
        print(('-'*10 + ' ')*len(headers))

    def row(self, rowdata):
        for d in rowdata:
            print(f'{d:>10s}', end=' ')
        print()
        
class CSVTableFormatter(TableFormatter):
    '''
    Output portfolio data in CSV format.
    '''
    def headings(self, headers):
        print(','.join(headers))

    def row(self, rowdata):
        print(','.join(rowdata))
        
class HTMLTableFormatter(TableFormatter):
    def headings(self, headers):
        s = ''
        for h in headers:
            s += f'<th>{h}<th>'
        print(f'<tr>{s}<th>')
    
    def row(self, rowdata):
        s = ''
        for h in rowdata:
            s += f'<td>{h}<td>'
        print(f'<tr>{s}<th>')
        
class FormattError(Exception):
    pass
        
def create_formatter(fmt):
    if fmt == 'csv':
        return CSVTableFormatter()
    elif fmt == "txt":
        return TextTableFormatter()
    elif fmt == 'html':
        return HTMLTableFormatter()
    else:
        raise FormattError(f'Format type {fmt} to avalible!')
    
def print_table(port, select, formatter: TableFormatter):
    # Print heading
    # h = port[0]
    # heading = [getattr(h, col) for col in select]
    formatter.headings(select)
    
    for s in port[1:]:
        s_list = [getattr(s,col) for col in select]
        formatter.row(s_list)