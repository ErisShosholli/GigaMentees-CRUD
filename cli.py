import argparse
import sys

import psycopg

import queries


# ---------------------------------------------------------------------------
# mentee subcommands
# ---------------------------------------------------------------------------

def cmd_mentee_add(args):
    try:
        new_id = queries.create_mentee(args.name, args.email, args.cohort)
        print(f"Created mentee id={new_id}.")
    except psycopg.errors.UniqueViolation:
        print(f"Error: a mentee with email {args.email!r} already exists.")
        sys.exit(1)
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


def cmd_mentee_list(args):
    try:
        rows = queries.list_mentees()
        if not rows:
            print("No mentees found.")
            return
        print(f"{'ID':<5} {'Full Name':<25} {'Email':<30} {'Cohort':<10} {'Enrolled'}")
        print("-" * 80)
        for row in rows:
            print(f"{row[0]:<5} {row[1]:<25} {row[2]:<30} {row[3]:<10} {row[4]}")
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


def cmd_mentee_update(args):
    try:
        updated = queries.update_mentee(args.id, args.cohort)
        if updated:
            print(f"Mentee {args.id} updated to cohort {args.cohort!r}.")
        else:
            print(f"No mentee found with id={args.id}.")
            sys.exit(1)
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


def cmd_mentee_delete(args):
    try:
        deleted = queries.delete_mentee(args.id)
        if deleted:
            print(f"Mentee {args.id} deleted.")
        else:
            print(f"No mentee found with id={args.id}.")
            sys.exit(1)
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


# ---------------------------------------------------------------------------
# report subcommands
# ---------------------------------------------------------------------------

def cmd_report_averages(args):
    try:
        rows = queries.average_score_per_mentee()
        if not rows:
            print("No assessment data found.")
            return
        print(f"{'Full Name':<25} {'Avg %':>8}")
        print("-" * 35)
        for name, avg_pct in rows:
            print(f"{name:<25} {float(avg_pct):>7.1f}%")
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


def cmd_report_below(args):
    try:
        rows = queries.mentees_below_threshold(args.threshold)
        if not rows:
            print(f"No mentees below {args.threshold}%.")
            return
        print(f"Mentees below {args.threshold}%:")
        print(f"{'Full Name':<25} {'Avg %':>8}")
        print("-" * 35)
        for name, avg_pct in rows:
            print(f"{name:<25} {float(avg_pct):>7.1f}%")
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


def cmd_report_assessments(args):
    try:
        rows = queries.assessment_summary()
        if not rows:
            print("No assessments found.")
            return
        print(f"{'Title':<30} {'#':>4} {'High':>6} {'Low':>6} {'Avg':>6}")
        print("-" * 56)
        for title, num, high, low, avg in rows:
            high_s = str(high) if high is not None else "-"
            low_s  = str(low)  if low  is not None else "-"
            avg_s  = str(avg)  if avg  is not None else "-"
            print(f"{title:<30} {num:>4} {high_s:>6} {low_s:>6} {avg_s:>6}")
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


# ---------------------------------------------------------------------------
# assessment subcommands
# ---------------------------------------------------------------------------

def cmd_assessment_record(args):
    scores = {}
    for item in args.scores:
        try:
            email, score_str = item.rsplit(":", 1)
            scores[email] = int(score_str)
        except ValueError:
            print(f"Error: invalid score format {item!r}. Expected email:score.")
            sys.exit(1)

    try:
        queries.record_assessment_with_scores(args.title, args.max, args.date, scores)
        print(f"Assessment {args.title!r} recorded with {len(scores)} score(s).")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except psycopg.errors.UniqueViolation:
        print("Error: a mentee already has a score for this assessment.")
        sys.exit(1)
    except psycopg.errors.ForeignKeyViolation as e:
        print(f"Error: foreign key violation — {e}")
        sys.exit(1)
    except psycopg.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="GigaAcademy Mentees Tracker")
    sub = parser.add_subparsers(dest="command", required=True)

    # mentee
    mentee = sub.add_parser("mentee")
    mentee_sub = mentee.add_subparsers(dest="subcommand", required=True)

    m_add = mentee_sub.add_parser("add")
    m_add.add_argument("--name", required=True)
    m_add.add_argument("--email", required=True)
    m_add.add_argument("--cohort", required=True)
    m_add.set_defaults(func=cmd_mentee_add)

    m_list = mentee_sub.add_parser("list")
    m_list.set_defaults(func=cmd_mentee_list)

    m_update = mentee_sub.add_parser("update")
    m_update.add_argument("id", type=int)
    m_update.add_argument("--cohort", required=True)
    m_update.set_defaults(func=cmd_mentee_update)

    m_delete = mentee_sub.add_parser("delete")
    m_delete.add_argument("id", type=int)
    m_delete.set_defaults(func=cmd_mentee_delete)

    # report
    report = sub.add_parser("report")
    report_sub = report.add_subparsers(dest="subcommand", required=True)

    r_avg = report_sub.add_parser("averages")
    r_avg.set_defaults(func=cmd_report_averages)

    r_below = report_sub.add_parser("below")
    r_below.add_argument("--threshold", type=float, required=True)
    r_below.set_defaults(func=cmd_report_below)

    r_assess = report_sub.add_parser("assessments")
    r_assess.set_defaults(func=cmd_report_assessments)

    # assessment
    assessment = sub.add_parser("assessment")
    assessment_sub = assessment.add_subparsers(dest="subcommand", required=True)

    a_record = assessment_sub.add_parser("record")
    a_record.add_argument("--title", required=True)
    a_record.add_argument("--max", type=int, required=True)
    a_record.add_argument("--date", required=True)
    a_record.add_argument("--scores", nargs="+", required=True)
    a_record.set_defaults(func=cmd_assessment_record)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
