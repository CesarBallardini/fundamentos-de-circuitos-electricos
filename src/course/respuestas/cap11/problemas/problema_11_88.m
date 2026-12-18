function problema_11_88()
  % Problema 11.88 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia y potencia aparente.
  % P = Vrms Irms cos θ; |S| = Vrms Irms.
  P = 110 * 2 * cos(deg2rad(55));
  printf('a) P = %.6g W\n', P);
  printf('b) |S| = %.6g VA\n', 110 * 2);
end
