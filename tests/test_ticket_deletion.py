"""Exercise the actual route body without connecting to the deployment database."""
import ast
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import TestCase, main
from unittest.mock import Mock

class Denied(Exception):
    def __init__(self, status): self.status = status

class TicketDeletionTests(TestCase):
    def invoke(self, role, issued=False):
        tree = ast.parse((Path(__file__).resolve().parents[1] / 'app.py').read_text(encoding='utf8'))
        route = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'delete_ticket')
        route.decorator_list = []
        ticket_type = NS(event_id=9, type='VIP')
        db = NS(session=Mock())
        ticket_query = Mock()
        ticket_query.filter_by.return_value.first.return_value = object() if issued else None
        def abort(status, **kwargs): raise Denied(status)
        context = dict(TicketType=NS(query=NS(get_or_404=lambda _: ticket_type)),
            Ticket=NS(query=ticket_query),User=NS(query=NS(get=lambda _:NS(user_type=role))),
            session={'user_id':1},db=db,abort=abort,flash=Mock(),redirect=lambda value:value,
            url_for=lambda endpoint, **kwargs:endpoint)
        exec(compile(ast.Module(body=[route],type_ignores=[]),'app.py','exec'),context)
        return context['delete_ticket'], db, ticket_query

    def test_organizer_cannot_delete_unscoped_event_ticket_type(self):
        route, db, query = self.invoke('organizer')
        with self.assertRaises(Denied) as error: route(2)
        self.assertEqual(error.exception.status,403)
        db.session.delete.assert_not_called()

    def test_issued_tickets_are_preserved(self):
        route, db, query = self.invoke('administrator',issued=True)
        with self.assertRaises(Denied) as error: route(2)
        self.assertEqual(error.exception.status,409)
        db.session.delete.assert_not_called()
        query.filter_by.return_value.delete.assert_not_called()

    def test_administrator_can_remove_unused_ticket_type(self):
        route, db, query = self.invoke('administrator')
        self.assertEqual(route(2),'manage_event_tickets')
        db.session.delete.assert_called_once()
        db.session.commit.assert_called_once()

if __name__ == '__main__': main()
