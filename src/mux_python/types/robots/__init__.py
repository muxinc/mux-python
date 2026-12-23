# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from . import directive, directive_automation, directive_condition_or, directive_condition_and, directive_list_response
from ... import _compat
from .directive import Directive as Directive
from .job_error import JobError as JobError
from .job_status import JobStatus as JobStatus
from .job_summary import JobSummary as JobSummary
from .job_resources import JobResources as JobResources
from .slimline_asset import SlimlineAsset as SlimlineAsset
from .directive_links import DirectiveLinks as DirectiveLinks
from .job_list_params import JobListParams as JobListParams
from .directive_binding import DirectiveBinding as DirectiveBinding
from .directive_subject import DirectiveSubject as DirectiveSubject
from .replaced_track_ids import ReplacedTrackIDs as ReplacedTrackIDs
from .directive_condition import DirectiveCondition as DirectiveCondition
from .directive_self_link import DirectiveSelfLink as DirectiveSelfLink
from .directive_automation import DirectiveAutomation as DirectiveAutomation
from .directive_list_params import DirectiveListParams as DirectiveListParams
from .job_directive_context import JobDirectiveContext as JobDirectiveContext
from .output_steering_scope import OutputSteeringScope as OutputSteeringScope
from .directive_condition_or import DirectiveConditionOr as DirectiveConditionOr
from .directive_binding_param import DirectiveBindingParam as DirectiveBindingParam
from .directive_condition_and import DirectiveConditionAnd as DirectiveConditionAnd
from .directive_create_params import DirectiveCreateParams as DirectiveCreateParams
from .directive_list_response import DirectiveListResponse as DirectiveListResponse
from .directive_subject_param import DirectiveSubjectParam as DirectiveSubjectParam
from .directive_update_params import DirectiveUpdateParams as DirectiveUpdateParams
from .directive_shots_resource import DirectiveShotsResource as DirectiveShotsResource
from .directive_track_resource import DirectiveTrackResource as DirectiveTrackResource
from .output_steering_taxonomy import OutputSteeringTaxonomy as OutputSteeringTaxonomy
from .directive_condition_param import DirectiveConditionParam as DirectiveConditionParam
from .directive_number_predicate import DirectiveNumberPredicate as DirectiveNumberPredicate
from .directive_string_predicate import DirectiveStringPredicate as DirectiveStringPredicate
from .output_steering_scope_param import OutputSteeringScopeParam as OutputSteeringScopeParam
from .directive_condition_or_param import DirectiveConditionOrParam as DirectiveConditionOrParam
from .directive_condition_and_param import DirectiveConditionAndParam as DirectiveConditionAndParam
from .directive_shots_resource_param import DirectiveShotsResourceParam as DirectiveShotsResourceParam
from .directive_track_resource_param import DirectiveTrackResourceParam as DirectiveTrackResourceParam
from .output_steering_taxonomy_param import OutputSteeringTaxonomyParam as OutputSteeringTaxonomyParam
from .output_steering_taxonomy_value import OutputSteeringTaxonomyValue as OutputSteeringTaxonomyValue
from .directive_number_predicate_param import DirectiveNumberPredicateParam as DirectiveNumberPredicateParam
from .directive_string_predicate_param import DirectiveStringPredicateParam as DirectiveStringPredicateParam
from .output_steering_taxonomy_value_param import OutputSteeringTaxonomyValueParam as OutputSteeringTaxonomyValueParam

# Rebuild cyclical models only after all modules are imported.
# This ensures that, when building the deferred (due to cyclical references) model schema,
# Pydantic can resolve the necessary references.
# See: https://github.com/pydantic/pydantic/issues/11250 for more context.
if _compat.PYDANTIC_V1:
    _refs = {
        "Directive": directive.Directive,
        "DirectiveAutomation": directive_automation.DirectiveAutomation,
        "DirectiveConditionAnd": directive_condition_and.DirectiveConditionAnd,
        "DirectiveConditionOr": directive_condition_or.DirectiveConditionOr,
        "DirectiveListResponse": directive_list_response.DirectiveListResponse,
    }
    directive.Directive.update_forward_refs(**_refs)  # type: ignore
    directive_automation.DirectiveAutomation.update_forward_refs(**_refs)  # type: ignore
    directive_condition_and.DirectiveConditionAnd.update_forward_refs(**_refs)  # type: ignore
    directive_condition_or.DirectiveConditionOr.update_forward_refs(**_refs)  # type: ignore
    directive_list_response.DirectiveListResponse.update_forward_refs(**_refs)  # type: ignore
else:
    directive.Directive.model_rebuild(_parent_namespace_depth=0)
    directive_automation.DirectiveAutomation.model_rebuild(_parent_namespace_depth=0)
    directive_condition_and.DirectiveConditionAnd.model_rebuild(_parent_namespace_depth=0)
    directive_condition_or.DirectiveConditionOr.model_rebuild(_parent_namespace_depth=0)
    directive_list_response.DirectiveListResponse.model_rebuild(_parent_namespace_depth=0)
