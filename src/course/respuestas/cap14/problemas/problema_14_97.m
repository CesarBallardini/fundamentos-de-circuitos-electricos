function problema_14_97()
  % Problema 14.97 (Alexander y Sadiku, 3.ª ed., sección 14.12): separador pasaaltas de un altavoz.
  % Nodal en los dos nodos; H(0) = 0 y H(∞) = RL/(Ri + RL).

  printf('H(s) = %s\n', '$\frac{s^{3}LC_1C_2R_L}{s^{3}LC_1C_2(R_i + R_L) + s^{2}\left[L(C_1 + C_2) + R_iR_LC_1C_2\right] + s(R_iC_1 + R_LC_2) + 1}$');
end
