import pytest
from sqlalchemy.exc import IntegrityError

from kaajrix.db import Answer, Application, ApplicationStatus, Job, get_engine, init_db, session_scope


@pytest.fixture()
def engine():
    return init_db(get_engine("sqlite://"))  # in-memory


def make_job(**kw):
    base = dict(source="greenhouse", external_id="1", company="Acme", title="Backend Intern",
                url="https://boards.greenhouse.io/acme/jobs/1")
    base.update(kw)
    return Job(**base)


def test_job_and_application_roundtrip(engine):
    with session_scope(engine) as s:
        job = make_job()
        job.applications.append(Application())
        s.add(job)
    with session_scope(engine) as s:
        job = s.query(Job).one()
        assert job.applications[0].status == ApplicationStatus.QUEUED.value


def test_same_job_cannot_be_saved_twice(engine):
    with pytest.raises(IntegrityError):
        with session_scope(engine) as s:
            s.add(make_job())
            s.add(make_job(url="https://other-url"))  # same source + external_id


def test_cannot_apply_twice_to_same_job(engine):
    with pytest.raises(IntegrityError):
        with session_scope(engine) as s:
            job = make_job()
            job.applications.extend([Application(), Application()])
            s.add(job)


def test_answers_bank_key_is_unique(engine):
    with session_scope(engine) as s:
        s.add(Answer(question_key="notice period", question_text="Notice period?", answer="Immediate"))
    with pytest.raises(IntegrityError):
        with session_scope(engine) as s:
            s.add(Answer(question_key="notice period", question_text="x", answer="y"))