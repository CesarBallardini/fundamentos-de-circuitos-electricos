function problema_14_96()
  % Problema 14.96 (Alexander y Sadiku, 3.ª ed., sección 14.12): separador pasabajas de un altavoz.
  % Nodal: Va = Vo(1 + sL/RL + s²LC2) y (Vi − Va)/Ri = sC1Va + Vo(1/RL + sC2), con s = jω.

  printf('H(ω) = %s\n', '$\frac{R_L}{(R_i + R_L) - \omega^{2}L(R_LC_2 + R_iC_1) + j\omega\left[L + R_iR_L(C_1 + C_2) - \omega^{2}R_iR_LLC_1C_2\right]}$');
end
