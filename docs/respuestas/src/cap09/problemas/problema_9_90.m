function problema_9_90()
  % Problema 9.90 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): una bobina medida con tres voltímetros.
  % |80 + R + jX| = 145/I y |R + jX| = 110/I; restando los cuadrados resulta R.
  I = 50 / 80;
  Z_total = 145 / I; Z_bobina = 110 / I;
  R = (Z_total^2 - Z_bobina^2 - 80^2) / (2 * 80);
  X = sqrt(Z_bobina^2 - R^2);
  printf('R = %.6g Ω\n', R);
  printf('L = %.6g mH\n', X / (2 * pi * 60) * 1e3);
end
