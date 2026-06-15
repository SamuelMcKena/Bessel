from __future__ import annotations

import bessel_twin_core as bt
from vbb_study import vbb_vector
from vbb_study.publication import vector as vector_schema


def test_current_lab_case1_is_limited_sop_encoded_and_lab_realizable():
    grid = bt.make_xy_grid(96, 0.25 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=1,
        kr_m_inv=0.95 / bt.um,
        waist_m=35.0 * bt.um,
        target="achievable_sop",
        method="B",
    )

    assert case["lab_realizable"] is True
    assert case["simulation_only"] is False
    assert case["uses_two_slm"] is True
    assert case["uses_shared_director_axis"] is True
    assert case["uses_waveplates"] is False

    row = vector_schema.annotate_vector_row(
        {
            "case_id": "current_lab_case1_sop",
            "model_level": "current_lab_approximation",
            "generation_method": "two_slm_same_axis_sop",
            "vector_mode": "sop_encoded_case1",
            "vector_model": "current_lab_case1_sop_encoded",
            "lab_realizable": case["lab_realizable"],
            "simulation_only": case["simulation_only"],
            "uses_two_slm": case["uses_two_slm"],
            "uses_shared_director_axis": case["uses_shared_director_axis"],
            "uses_waveplates": case["uses_waveplates"],
        },
        run_id="test",
    )
    assert row["hardware_status"] == "current_lab_realizable"


def test_ideal_radial_without_extra_elements_is_not_current_lab_realizable():
    decision = vbb_vector.lab_vector_realizability("radial")
    row = vector_schema.annotate_vector_row(
        {
            "case_id": "ideal_radial_target",
            "model_level": "ideal_target",
            "generation_method": "qplate_or_vector_converter",
            "vector_mode": "radial",
            "vector_model": "ideal_jones_target",
            "lab_realizable": decision["lab_realizable"],
            "simulation_only": decision["simulation_only"],
            "requires_element": "qplate_or_vector_mode_converter",
        },
        run_id="test",
    )

    assert row["lab_realizable"] is False
    assert row["hardware_status"] == "future_hardware_required"


def test_paper_replica_route_is_simulation_only_not_current_lab():
    row = vector_schema.annotate_vector_row(
        {
            "case_id": "paper_replica",
            "model_level": "paper_replica",
            "generation_method": "paper_replica_simulation",
            "vector_mode": "paper_replica",
            "vector_model": "paper_replica_baliyan_nishchal",
            "lab_realizable": False,
            "simulation_only": True,
            "requires_element": "waveplate_chain",
            "uses_waveplates": True,
            "uses_two_slm": True,
        },
        run_id="test",
    )

    assert row["hardware_status"] == "simulation_only"
    assert row["lab_realizable"] is False
    assert row["simulation_only"] is True
