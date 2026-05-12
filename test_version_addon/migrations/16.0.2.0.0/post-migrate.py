import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    """Set default description on existing records after upgrade to 16.0.2.0.0."""
    cr.execute(
        "UPDATE test_item SET description = 'migrated from v1' WHERE description IS NULL"
    )
    _logger.info("test_version_addon migration 16.0.2.0.0: updated %d records", cr.rowcount)
