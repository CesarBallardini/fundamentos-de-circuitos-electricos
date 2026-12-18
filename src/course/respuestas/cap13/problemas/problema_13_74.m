function problema_13_74()
  % Problema 13.74 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Δ 4:1 con una carga de 120 kW.
  % S = P/fp; IL = S/(sqrt(3) VL); en delta, Ifase = IL/sqrt(3).
  VLp = 2400;
  VLs = VLp / 4;
  S = 120e3 / 0.8;
  ILS = S / (sqrt(3) * VLs); ILP = S / (sqrt(3) * VLp);
  printf('conexión = %s\n', 'Δ-Δ');
  printf('ILS = %.6g A\n', ILS);
  printf('IPS = %.6g A\n', ILS / sqrt(3));
  printf('ILP = %.6g A\n', ILP);
  printf('IPP = %.6g A\n', ILP / sqrt(3));
  printf('S por fase = %.6g kVA\n', S / 3 / 1e3);
end
