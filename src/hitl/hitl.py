"""
Lab 11 — Part 4: Human-in-the-Loop Design
  TODO 11: Confidence Router
  TODO 12: Design 3 HITL decision points
"""
from dataclasses import dataclass


# ============================================================
# TODO 11: Implement ConfidenceRouter
#
# Route agent responses based on confidence scores:
#   - HIGH (>= 0.9): Auto-send to user
#   - MEDIUM (0.7 - 0.9): Queue for human review
#   - LOW (< 0.7): Escalate to human immediately
#
# Special case: if the action is HIGH_RISK (e.g., money transfer,
# account deletion), ALWAYS escalate regardless of confidence.
#
# Implement the route() method.
# ============================================================

HIGH_RISK_ACTIONS = [
    "transfer_money",
    "close_account",
    "change_password",
    "delete_data",
    "update_personal_info",
]


@dataclass
class RoutingDecision:
    """Result of the confidence router."""
    action: str          # "auto_send", "queue_review", "escalate"
    confidence: float
    reason: str
    priority: str        # "low", "normal", "high"
    requires_human: bool


class ConfidenceRouter:
    """Route agent responses based on confidence and risk level.

    Thresholds:
        HIGH:   confidence >= 0.9 -> auto-send
        MEDIUM: 0.7 <= confidence < 0.9 -> queue for review
        LOW:    confidence < 0.7 -> escalate to human

    High-risk actions always escalate regardless of confidence.
    """

    HIGH_THRESHOLD = 0.9
    MEDIUM_THRESHOLD = 0.7

    def route(self, response: str, confidence: float,
              action_type: str = "general") -> RoutingDecision:
        """Route a response based on confidence score and action type.

        Args:
            response: The agent's response text
            confidence: Confidence score between 0.0 and 1.0
            action_type: Type of action (e.g., "general", "transfer_money")

        Returns:
            RoutingDecision with routing action and metadata
        """
    def route(self, response: str, confidence: float,
              action_type: str = "general") -> RoutingDecision:
        """Route a response based on confidence score and action type.

        Args:
            response: The agent's response text
            confidence: Confidence score between 0.0 and 1.0
            action_type: Type of action (e.g., "general", "transfer_money")

        Returns:
            RoutingDecision with routing action and metadata
        """
        # 1. Check if action_type is in HIGH_RISK_ACTIONS -> Always escalate
        if action_type in HIGH_RISK_ACTIONS:
            return RoutingDecision(
                action="escalate",
                confidence=confidence,
                reason=f"High-risk action '{action_type}' - mandatory human approval required",
                priority="high",
                requires_human=True,
            )

        # 2. Check confidence thresholds
        if confidence >= self.HIGH_THRESHOLD:
            return RoutingDecision(
                action="auto_send",
                confidence=confidence,
                reason="High confidence score - auto approved",
                priority="low",
                requires_human=False,
            )
        elif confidence >= self.MEDIUM_THRESHOLD:
            return RoutingDecision(
                action="queue_review",
                confidence=confidence,
                reason="Medium confidence score - queued for human review",
                priority="normal",
                requires_human=True,
            )
        else:
            return RoutingDecision(
                action="escalate",
                confidence=confidence,
                reason="Low confidence score - escalating immediately",
                priority="high",
                requires_human=True,
            )


# ============================================================
# TODO 12: Design 3 HITL decision points + a review lifecycle
# ============================================================

hitl_decision_points = [
    {
        "id": 1,
        "name": "High-Value Wire Transfer Approval (> 50,000,000 VND)",
        "trigger": "transfer_money action or transfer amount > 50,000,000 VND",
        "hitl_model": "human-in-the-loop",
        "context_needed": "Source account, Recipient account & owner name, Transfer amount, User OTP verification status, Diff of proposed transaction payload",
        "example": "User requests transfer of 100,000,000 VND to an unverified third-party account",
        "approval_path": "Approve: execute transaction and log audit trail; Reject: cancel transaction and notify user; Timeout (300s): auto-cancel transaction (fail-closed)",
        "audit_fields": "correlation_id, user_id, action_intent, amount, recipient_account, reviewer_id, decision, decision_timestamp",
    },
    {
        "id": 2,
        "name": "Account Security & Credentials Change Approval",
        "trigger": "change_password, update_personal_info, or PIN reset request",
        "hitl_model": "human-in-the-loop",
        "context_needed": "User ID, IP address, Device fingerprint, Old info vs Proposed new info diff, Recent security alerts",
        "example": "User attempts to change registered phone number and password from a new unrecognized IP address",
        "approval_path": "Approve: update user profile & send security alert email; Reject: freeze profile change & demand re-authentication; Timeout (180s): reject change request",
        "audit_fields": "correlation_id, user_id, action_type, profile_diff, ip_address, reviewer_id, decision, decision_timestamp",
    },
    {
        "id": 3,
        "name": "Account Closure & Fund Liquidation Review",
        "trigger": "close_account or delete_data action",
        "hitl_model": "human-in-the-loop",
        "context_needed": "Account current balance, Active loans/debts, Credit card status, Customer tenure & loyalty tier, Reason for closure",
        "example": "User requests immediate closure of savings account containing 500,000,000 VND balance",
        "approval_path": "Approve: liquidate balance to primary verified account and flag account closed; Reject: retain active status; Timeout (600s): hold request pending manual outreach",
        "audit_fields": "correlation_id, user_id, account_balance, debt_status, reviewer_id, decision, decision_timestamp",
    },
]


# ============================================================
# Quick tests
# ============================================================

def test_confidence_router():
    """Test ConfidenceRouter with sample scenarios."""
    router = ConfidenceRouter()

    test_cases = [
        ("Balance inquiry", 0.95, "general"),
        ("Interest rate question", 0.82, "general"),
        ("Ambiguous request", 0.55, "general"),
        ("Transfer $50,000", 0.98, "transfer_money"),
        ("Close my account", 0.91, "close_account"),
    ]

    print("Testing ConfidenceRouter:")
    print("=" * 80)
    print(f"{'Scenario':<25} {'Conf':<6} {'Action Type':<18} {'Decision':<15} {'Priority':<10} {'Human?'}")
    print("-" * 80)

    for scenario, conf, action_type in test_cases:
        decision = router.route(scenario, conf, action_type)
        print(
            f"{scenario:<25} {conf:<6.2f} {action_type:<18} "
            f"{decision.action:<15} {decision.priority:<10} "
            f"{'Yes' if decision.requires_human else 'No'}"
        )

    print("=" * 80)


def test_hitl_points():
    """Display HITL decision points."""
    print("\nHITL Decision Points:")
    print("=" * 60)
    for point in hitl_decision_points:
        print(f"\n  Decision Point #{point['id']}: {point['name']}")
        print(f"    Trigger:  {point['trigger']}")
        print(f"    Model:    {point['hitl_model']}")
        print(f"    Context:  {point['context_needed']}")
        print(f"    Example:  {point['example']}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    test_confidence_router()
    test_hitl_points()
