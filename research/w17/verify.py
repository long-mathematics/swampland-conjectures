"""Run the W17 finite, symbolic and numerical checks from any working directory."""
from pathlib import Path
import os
import subprocess
import sys

root = Path(__file__).resolve().parent
scripts = ("checks/spectrum.py", "checks/characters.py", "checks/boundary.py", "checks/sewing.py", "checks/five_probe.py", "checks/torus_phase.py", "checks/eta_flow.py", "checks/strip.py", "checks/infrared.py", "checks/infrared_sewing.py", "checks/scroll.py", "checks/scroll_index.py", "checks/elliptic_degrees.py", "checks/multiple_point.py", "checks/two_points.py", "checks/lines.py", "checks/translated_pair.py", "checks/several_sections.py", "checks/reflection.py", "checks/quartic_family.py", "checks/quartic_moduli.py", "checks/ruling_phase.py", "checks/ruling_bound.py", "checks/flat_action.py", "checks/exchanged_fibers.py", "checks/ruling_chains.py", "checks/translation_vanishing.py", "checks/vertical_orientations.py", "checks/scroll_sign.py", "checks/quotient_vertical.py", "checks/scroll_characteristic.py", "checks/ten_geometry.py", "checks/ten_fibers.py", "checks/ten_vertical.py", "checks/fixed_orbit.py", "checks/conic_chains.py", "checks/ten_isometries.py", "checks/dual_circle.py", "checks/dual_collapse.py", "checks/dual_stability.py", "checks/dual_sweep.py", "checks/dual_selection.py", "checks/flat_meridian.py", "checks/spin_return.py", "checks/spin_pair.py", "checks/spin_cylinder.py", "checks/spin_signal.py", "checks/spin_dilution.py", "checks/spin_escape.py", "checks/bent_light.py", "checks/bent_metric.py", "checks/mixed_trace.py", "checks/bent_control.py", "checks/magnetic_link.py", "checks/magnetic_throat.py", "checks/common_scale.py", "checks/torsion_duration.py", "checks/isometry_kernel.py", "checks/eighth_sector.py", "checks/vanishing_spheres.py", "checks/lens_caps.py", "checks/relative_caps.py", "checks/moving_curves.py", "checks/moving_caps.py", "checks/moving_evolution.py", "checks/moving_signal.py", "checks/moving_radiation.py", "checks/moving_quantum.py", "checks/profile_form.py", "checks/profile_levels.py", "checks/joined_profile.py", "checks/slow_turns.py", "checks/turn_reading.py", "checks/profile_walls.py", "checks/profile_range.py", "checks/ruling_density.py", "checks/wound_rulings.py", "checks/boosted_ends.py", "checks/end_stress.py", "checks/cap_stress.py", "checks/periodic_m5.py", "checks/dust_cylinder.py", "checks/dust_closure.py", "checks/dust_reading.py", "checks/dust_angular.py", "checks/wave_cylinder.py", "checks/wave_closure.py", "checks/vacuum_cylinder.py", "checks/vacuum_signal.py", "checks/vacuum_mouths.py", "checks/melvin_recovery.py", "checks/radial_lifetime.py", "checks/folded.py", "checks/window.py", "checks/compton.py", "checks/forward.py", "checks/response.py", "checks/flag.py", "checks/triangles.py",
           "checks/spin_glue.py", "checks/selection.py", "checks/odd_normalizer.py", "checks/threshold_trace.py", "checks/quadrupole.py",
           "checks/ward_vertex.py", "checks/lightfront.py", "checks/continuum.py", "checks/exchange.py",
           "checks/aligned.py", "checks/contact.py", "checks/soft_cloud.py",
           "checks/oscillators.py", "checks/instantons.py",
           "checks/electric_flux.py", "checks/paired_handle.py",
           "checks/fixed_current.py", "checks/screening.py",
           "checks/circle_frame.py", "checks/circle_product.py",
           "checks/circle_open.py", "checks/circle_link.py",
           "checks/circle_tensor.py", "checks/circle_geometry.py", "checks/circle_fixed.py", "checks/shift_spin.py", "checks/shift_helicity.py", "checks/projective_quadrics.py", "checks/point_orientation.py", "checks/spin_k_split.py", "checks/elliptic_octics.py", "checks/four_by_four.py", "checks/even_quartics.py", "checks/primitive_maps.py", "checks/null_alignment.py", "checks/quintic_periods.py", "checks/quintic_ends.py", "checks/conifold_ends.py", "checks/conifold_flux.py", "checks/higgs_energy.py", "checks/higgs_flux.py", "checks/higgs_circle.py", "checks/conifold_limit.py", "checks/conifold_matching.py", "checks/higgs_mass.py", "checks/higgs_horizons.py", "checks/higgs_bridge.py", "checks/photon_dressing.py", "checks/higgs_evolution.py", "checks/photon_quantum.py", "checks/support_descent.py", "checks/chain_relations.py", "checks/chain_locus.py", "checks/real_conifold.py", "checks/vertical_lines.py", "checks/extremal_support.py", "checks/flop_chambers.py",
           "checks/chl_filling.py", "checks/chl_periods.py", "checks/chl_handle.py",
           "checks/chl_end.py", "checks/chl_pair.py",
           "checks/chl_selection.py", "checks/chl_probe.py",
           "checks/chl_slopes.py", "checks/chl_free.py", "checks/chl_exterior.py",
           "checks/chl_barrier.py", "checks/bolt.py", "checks/bolt_flux.py", "checks/bolt_lattice.py",
           "checks/bolt_data.py", "checks/bolt_shell.py", "checks/bolt_local.py",
           "checks/bolt_spin.py", "checks/bolt_caps.py",
           "checks/bolt_null.py", "checks/bolt_pulse.py",
           "checks/cones.py", "checks/twins.py", "checks/twin_caps.py", "checks/acceleration.py",
           "checks/localized.py", "checks/lens.py", "checks/factor.py",
           "checks/walls.py",
           "checks/link.py", "checks/symmetry.py", "checks/braided_orbits.py", "checks/rotating_link.py", "checks/collision_test.py", "checks/missing_label.py", "checks/chamber_braids.py", "checks/single_orbit.py", "checks/total_clutch.py", "checks/normal_flux.py", "checks/zero_winding.py", "checks/fermat_link.py", "checks/circuit_flux.py", "checks/shear_criterion.py", "checks/triangle_flows.py",
           "checks/geometry.py", "checks/parity.py", "checks/instability.py",
           "checks/current.py", "checks/centerless.py", "checks/pauli_flux.py", "checks/quarter_flux.py", "checks/quarter_gravity.py", "checks/quarter_signals.py", "checks/continuous_tubes.py", "checks/k3_weights.py", "checks/k3_pairs.py", "checks/k3_tubes.py", "checks/k3_charge.py", "checks/split_photon.py", "checks/split_nodes.py", "checks/split_spheres.py", "checks/split_barrier.py", "checks/split_surgery.py", "checks/split_pair.py", "checks/split_waves.py", "checks/split_stationary.py", "checks/split_duration.py", "checks/split_focus.py", "checks/segment_duration.py", "checks/block_duration.py", "checks/split_monopole.py", "checks/split_evolution.py", "checks/split_circuits.py", "checks/k3_half.py", "checks/k3_escape.py", "checks/split_stability.py", "checks/split_local_barrier.py", "checks/split_screening.py", "checks/split_stationary_screen.py", "checks/transverse.py", "checks/pulse.py",
           "checks/weyl_chain.py", "checks/finite_chain.py", "checks/traction.py",
           "checks/rotating.py", "checks/balance.py", "checks/dilaton_cap.py",
           "checks/images.py", "checks/dilaton_neck.py", "checks/thermal_probe.py", "checks/round_cuts.py", "checks/matched_temperature.py", "checks/polarization.py",
           "check_type_k.py")
if __name__ == "__main__":
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    for script in scripts:
        print("Running", script, flush=True)
        subprocess.run([sys.executable, "-B", str(root / script)], cwd=root,
                       check=True, env=env)
    print("Passed", len(scripts), "W17 checks.")
