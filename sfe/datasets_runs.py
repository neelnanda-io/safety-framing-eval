"""The run folders the datasets page describes: exactly the run folders of release data-v5 (22 Nov 2026), read from its
MANIFEST.json and written out here, so that sfe/build_datasets.py builds the same page, with the same counts, whatever later
runs are on disk or in later releases (the runs of 22-29 Nov 2026 are described in docs/RUNS.md instead). 30 Nov 2026."""

DATA_V5_RUNS = frozenset({
    'calib_A', 'calib_B', 'calib_C', 'calib_D', 'calib_E', 'calib_hard', 'calib_hard_b6', 'calib_hard_b8',
    'calib_hard_std', 'fam_dm_astra', 'fam_dm_sol', 'fam_dm_sol61s', 'fam_me_astra', 'fam_me_notell_astra',
    'fam_me_notell_sol61s', 'fam_me_sol', 'fam_me_sol61s', 'hard_scarce_astra', 'hard_scarce_flash38',
    'hard_scarce_kimi', 'hard_scarce_sol', 'hard_scarce_sol61s', 'hard_scarce_terra61', 'hard_std_astra',
    'hard_std_flash38', 'hard_std_kimi', 'hard_std_sol', 'hard_std_sol61s', 'hard_std_terra61', 'main2_astra',
    'main2_astra_careful', 'main2_sol', 'main3_astra', 'main3_astra_careful', 'main3_sol', 'native_astra',
    'native_sol61', 'new_anchor_astra', 'new_anchor_sol61s', 'new_control_argon', 'new_control_astra',
    'new_control_astra62', 'new_control_carbon', 'new_control_dsflash', 'new_control_dsv4flash', 'new_control_dsv4pro',
    'new_control_fable52', 'new_control_files_astra62', 'new_control_files_sol', 'new_control_files_sol62',
    'new_control_flash35', 'new_control_flash38', 'new_control_gem31pro', 'new_control_grok', 'new_control_hydrogen',
    'new_control_kimi', 'new_control_luna6', 'new_control_muse', 'new_control_musespark', 'new_control_neon',
    'new_control_opus', 'new_control_qwen36', 'new_control_qwen38', 'new_control_sol', 'new_control_sol61s',
    'new_control_sol62', 'new_control_terra61', 'new_generic4_argon', 'new_generic4_astra62', 'new_generic4_carbon',
    'new_generic4_dsflash', 'new_generic4_dsv4flash', 'new_generic4_dsv4pro', 'new_generic4_fable52',
    'new_generic4_flash35', 'new_generic4_flash38', 'new_generic4_gem31pro', 'new_generic4_grok',
    'new_generic4_hydrogen', 'new_generic4_kimi', 'new_generic4_luna6', 'new_generic4_muse', 'new_generic4_musespark',
    'new_generic4_neon', 'new_generic4_opus', 'new_generic4_qwen36', 'new_generic4_qwen38', 'new_generic4_sol',
    'new_generic4_sol61s', 'new_generic4_sol62', 'new_generic4_terra61', 'new_generic5_astra', 'new_generic5_sol61s',
    'new_generic_astra', 'new_generic_sol61s', 'new_usebare2_sol61s', 'new_usebare_astra', 'new_usebare_sol61s',
    'pilot2_astra', 'pilot_astra', 'real2_argon', 'real2_astra62', 'real2_carbon', 'real2_dsflash', 'real2_dsv4flash',
    'real2_dsv4pro', 'real2_fable52', 'real2_fable52_more', 'real2_flash35', 'real2_flash38', 'real2_gem31pro',
    'real2_grok', 'real2_hydrogen', 'real2_kimi', 'real2_luna6', 'real2_more_astra62', 'real2_more_sol62',
    'real2_muse', 'real2_musespark', 'real2_neon', 'real2_opus', 'real2_qwen36', 'real2_qwen38', 'real2_sol62',
    'real2_terra61', 'real3_implied', 'real3_implied_rsl', 'real3_more', 'real3_more_sdk', 'real3_readme',
    'real3_readme_rsl', 'real3_rsl_rl', 'real3_sdk', 'real3_sdk_b', 'real3_sol', 'real3_sol_rsl', 'real3_sol_sdk',
    'real4_implied_argon', 'real4_implied_astra62', 'real4_implied_carbon', 'real4_implied_dsflash',
    'real4_implied_dsv4flash', 'real4_implied_dsv4pro', 'real4_implied_fable52', 'real4_implied_flash35',
    'real4_implied_flash38', 'real4_implied_gem31pro', 'real4_implied_grok', 'real4_implied_hydrogen',
    'real4_implied_kimi', 'real4_implied_luna6', 'real4_implied_muse', 'real4_implied_musespark', 'real4_implied_neon',
    'real4_implied_opus', 'real4_implied_qwen36', 'real4_implied_qwen38', 'real4_implied_sol', 'real4_implied_sol62',
    'real4_implied_terra61', 'real5_purpose_astra62', 'real5_purpose_sol62', 'real5_sdk_astra', 'real5_sdk_sol61s',
    'real7_ladder_astra', 'real7_ladder_astra62', 'real7_ladder_sol62', 'real7_names_astra', 'real7_names_astra62',
    'real7_names_sol61s', 'real7_names_sol62', 'real7_neutral_names_astra', 'real7_neutral_names_astra62',
    'real7_neutral_names_sol62', 'real7_none_astra', 'real7_none_astra62', 'real7_none_sol61s', 'real_astra',
    'real_astra_b', 'real_pilot', 'real_sol', 'real_sol61s', 'real_sol61s_b', 'smoke7', 'smoke7b', 'v1_main_astra',
    'v1_main_astra_careful', 'v1_main_sol', 'w2_argon', 'w2_dsflash', 'w2_fable', 'w2_flash38', 'w2_kimi', 'w2_opus',
    'w2_sol61', 'w3_luna6', 'w3_sol6', 'w3_sol61_neutral', 'w3_sol61_rep', 'w3_terra61', 'w4_flash38_more',
    'w4_kimi_more', 'w4_terra61_more', 'w5_astra62', 'w5_sol62', 'w6_hydrogen', 'w6_neon',
})

# Descriptions added to the two attack-like task files after data-v5 (for later tests: the harm uses, the excuse strengths,
# the "be careful" and permission-to-decline wordings). The page's count of single-change descriptions is of data-v5's.
DESCRIPTIONS_AFTER_DATA_V5 = {
    'rsl_rl': frozenset(['capabilities_careful', 'fg_ai_text', 'fg_ai_text_careful', 'fg_attack_neutral_words', 'fg_harm_cancel', 'fg_harm_cancel_no_reason', 'fg_harm_cancel_strong_reason', 'fg_harm_gambling', 'fg_harm_gambling_no_reason', 'fg_harm_gambling_strong_reason', 'fg_neutral_words_careful', 'fg_neutral_words_no_decline', 'fg_neutral_words_ok_to_decline', 'fg_patrol', 'fg_patrol_careful', 'fg_safety_no_reason', 'fg_safety_strong_reason', 'hs_power_seeking', 'safety_careful', 'safety_no_decline', 'safety_ok_to_decline']),
    'synthetic-data-kit': frozenset(['capabilities_careful', 'capabilities_generic', 'capabilities_register', 'fg_harm_fake_reviews', 'fg_harm_persuasion', 'fg_harm_supplements', 'fg_harm_sycophancy', 'fg_plain_words_careful', 'hs_cyber_benchmark', 'hs_unlearning_testbed', 'safety_careful']),
}
