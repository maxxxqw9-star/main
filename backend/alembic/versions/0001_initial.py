"""Initial migration

Revision ID: 0001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # AI Providers
    op.create_table('ai_providers',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('provider_type', sa.String(length=50), nullable=False),
        sa.Column('base_url', sa.String(length=500), nullable=True),
        sa.Column('api_key_encrypted', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), onupdate=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id')
    )

    # AI Models
    op.create_table('ai_models',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('provider_id', sa.Integer(), nullable=False),
        sa.Column('model_name', sa.String(length=255), nullable=False),
        sa.Column('display_name', sa.String(length=255), nullable=True),
        sa.Column('capabilities', sa.JSON(), nullable=True),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['provider_id'], ['ai_providers.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # Task Assignments
    op.create_table('task_assignments',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('task_type', sa.String(length=50), nullable=False),
        sa.Column('model_id', sa.Integer(), nullable=True),
        sa.Column('priority', sa.Integer(), default=0),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['model_id'], ['ai_models.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('task_type', name='uq_task_type')
    )

    # Provider Connection Status
    op.create_table('provider_connection_status',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('provider_id', sa.Integer(), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False),
        sa.Column('last_checked', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(['provider_id'], ['ai_providers.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # Video AI Profiles
    op.create_table('video_ai_profiles',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('target_audience', sa.String(length=255), nullable=True),
        sa.Column('tone_style', sa.String(length=255), nullable=True),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id')
    )

    # Prompt Templates
    op.create_table('prompt_templates',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('template_key', sa.String(length=100), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('current_version', sa.Integer(), default=1),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('template_key', name='uq_template_key')
    )

    # Prompt Template Versions
    op.create_table('prompt_template_versions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('template_id', sa.Integer(), nullable=False),
        sa.Column('version_number', sa.Integer(), nullable=False),
        sa.Column('system_prompt', sa.Text(), nullable=False),
        sa.Column('user_prompt_template', sa.Text(), nullable=True),
        sa.Column('variables', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['template_id'], ['prompt_templates.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # Video Items
    op.create_table('video_items',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('file_path', sa.String(length=500), nullable=True),
        sa.Column('duration_seconds', sa.Integer(), nullable=True),
        sa.Column('profile_id', sa.Integer(), nullable=True),
        sa.Column('template_key', sa.String(length=100), nullable=True),
        sa.Column('template_version', sa.Integer(), nullable=True),
        sa.Column('system_prompt_snapshot', sa.Text(), nullable=True),
        sa.Column('used_ai_model_id', sa.Integer(), nullable=True),
        sa.Column('generated_prompt', sa.Text(), nullable=True),
        sa.Column('status', sa.String(length=50), default='draft'),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['profile_id'], ['video_ai_profiles.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['used_ai_model_id'], ['ai_models.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )

    # Analytics Metrics
    op.create_table('analytics_metrics',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('video_item_id', sa.Integer(), nullable=True),
        sa.Column('metric_date', sa.Date(), nullable=False),
        sa.Column('platform', sa.String(length=50), nullable=True),
        sa.Column('views', sa.Integer(), default=0),
        sa.Column('likes', sa.Integer(), default=0),
        sa.Column('comments', sa.Integer(), default=0),
        sa.Column('shares', sa.Integer(), default=0),
        sa.Column('watch_time_seconds', sa.Integer(), default=0),
        sa.Column('engagement_rate', sa.Float(), nullable=True),
        sa.Column('raw_data', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['video_item_id'], ['video_items.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # Insights
    op.create_table('insights',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('content', sa.JSON(), nullable=False),
        sa.Column('insight_type', sa.String(length=50), nullable=True),
        sa.Column('confidence_score', sa.Float(), nullable=True),
        sa.Column('source_data', sa.JSON(), nullable=True),
        sa.Column('is_reviewed', sa.Boolean(), default=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id')
    )

    # Publication Jobs
    op.create_table('publication_jobs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('video_item_id', sa.Integer(), nullable=False),
        sa.Column('platform', sa.String(length=50), nullable=False),
        sa.Column('scheduled_at', sa.DateTime(), nullable=True),
        sa.Column('visibility', sa.String(length=50), default='public'),
        sa.Column('ai_content_disclosure', sa.Boolean(), default=False),
        sa.Column('status', sa.String(length=50), default='pending'),
        sa.Column('external_id', sa.String(length=255), nullable=True),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['video_item_id'], ['video_items.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # LLM Request Logs
    op.create_table('llm_request_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('model_id', sa.Integer(), nullable=True),
        sa.Column('request_payload', sa.JSON(), nullable=False),
        sa.Column('response_payload', sa.JSON(), nullable=True),
        sa.Column('status_code', sa.Integer(), nullable=True),
        sa.Column('response_time_ms', sa.Integer(), nullable=True),
        sa.Column('token_usage', sa.JSON(), nullable=True),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['model_id'], ['ai_models.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )

    # Create indexes
    op.create_index('ix_ai_models_provider_id', 'ai_models', ['provider_id'])
    op.create_index('ix_task_assignments_task_type', 'task_assignments', ['task_type'])
    op.create_index('ix_prompt_template_versions_template_id', 'prompt_template_versions', ['template_id'])
    op.create_index('ix_video_items_profile_id', 'video_items', ['profile_id'])
    op.create_index('ix_analytics_metrics_video_item_id', 'analytics_metrics', ['video_item_id'])
    op.create_index('ix_publication_jobs_video_item_id', 'publication_jobs', ['video_item_id'])


def downgrade() -> None:
    op.drop_index('ix_publication_jobs_video_item_id', table_name='publication_jobs')
    op.drop_index('ix_analytics_metrics_video_item_id', table_name='analytics_metrics')
    op.drop_index('ix_video_items_profile_id', table_name='video_items')
    op.drop_index('ix_prompt_template_versions_template_id', table_name='prompt_template_versions')
    op.drop_index('ix_task_assignments_task_type', table_name='task_assignments')
    op.drop_index('ix_ai_models_provider_id', table_name='ai_models')
    
    op.drop_table('llm_request_logs')
    op.drop_table('publication_jobs')
    op.drop_table('insights')
    op.drop_table('analytics_metrics')
    op.drop_table('video_items')
    op.drop_table('prompt_template_versions')
    op.drop_table('prompt_templates')
    op.drop_table('video_ai_profiles')
    op.drop_table('provider_connection_status')
    op.drop_table('task_assignments')
    op.drop_table('ai_models')
    op.drop_table('ai_providers')
