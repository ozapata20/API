import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock, patch

from negocio import negocio_posts
from presentación import presentacion_posts


class PostsInputValidationTests(unittest.TestCase):
    def test_create_retries_invalid_ids_and_empty_or_long_text(self):
        user_input = [
            "0",
            "11",
            "1",
            "",
            "T" * 201,
            "Título",
            " ",
            "Contenido",
        ]
        with (
            patch("builtins.input", side_effect=user_input),
            patch("presentación.presentacion_posts.post_posts") as post_posts,
            redirect_stdout(StringIO()),
        ):
            presentacion_posts.crear_post()

        post_posts.assert_called_once_with(1, "Título", "Contenido")

    def test_update_validates_resource_and_user_ids_and_text(self):
        user_input = [
            "0",
            "101",
            "1",
            "0",
            "11",
            "2",
            "",
            "Título",
            " ",
            "Contenido",
        ]
        with (
            patch("builtins.input", side_effect=user_input),
            patch("presentación.presentacion_posts.update_post") as update_post,
            redirect_stdout(StringIO()),
        ):
            presentacion_posts.actualizar_post()

        update_post.assert_called_once_with(1, 2, "Título", "Contenido")

    def test_delete_retries_ids_outside_resource_range(self):
        with (
            patch("builtins.input", side_effect=["0", "101", "1"]),
            patch("presentación.presentacion_posts.delete_post") as delete_post,
            redirect_stdout(StringIO()),
        ):
            presentacion_posts.eliminar_post()

        delete_post.assert_called_once_with(1)


class PostsSimulationNoticeTests(unittest.TestCase):
    def test_all_mutations_report_they_are_simulated(self):
        success = Mock(status_code=201, content=b"")
        cases = (
            ("post", lambda: negocio_posts.post_posts(1, "Título", "Contenido")),
            (
                "put",
                lambda: negocio_posts.update_post(1, 1, "Título", "Contenido"),
            ),
            ("delete", lambda: negocio_posts.delete_post(1)),
        )

        for method, operation in cases:
            with self.subTest(method=method):
                output = StringIO()
                with patch.object(
                    negocio_posts.requests, method, return_value=success
                ), redirect_stdout(output):
                    operation()

                self.assertIn("simulada; no queda guardada", output.getvalue())


if __name__ == "__main__":
    unittest.main()
