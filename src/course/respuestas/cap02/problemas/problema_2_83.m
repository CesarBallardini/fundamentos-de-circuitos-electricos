function problema_2_83()
  % Problema 2.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un divisor que alimenta dos dispositivos.
  % Divisor R1-R2 diseñado sin la caída del fusible; luego se verifica con ella por análisis nodal.
  i_R2 = 25e-3;                         % elección de diseño, A
  R2 = 9 / i_R2;
  R1 = (24 - 9) / (i_R2 + 0.045 / 9);
  % Verificación por nodos (F: dispositivo 2; M: dispositivo 1), con la batería y el fusible en Norton.
  R_d2 = 24^2 / 0.480; R_d1 = 9^2 / 0.045;
  G = [1/2 + 1/R_d2 + 1/R1, -1/R1;
       -1/R1,               1/R1 + 1/R2 + 1/R_d1];
  v = G \ [24 / 2; 0];
  printf('R1 = %.6g Ω\n', R1);
  printf('R2 = %.6g Ω\n', R2);
  printf('I fusible = %.6g mA\n', (24 - v(1)) / 2 * 1e3);
  printf('V dispositivo 1 = %.6g V\n', v(2));
  printf('V dispositivo 2 = %.6g V\n', v(1));
end
