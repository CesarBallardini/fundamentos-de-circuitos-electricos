function problema_de_practica_13_12()
  % Problema de práctica 13.12 (Alexander y Sadiku, 3.ª ed., sección 13.7, p. 586): un banco Δ-Δ para una planta.
  % ILs = P/(√3 VLs fp), n = VLs/VLp, ILp = n ILs, S por unidad = S/3.
  % Respuesta del libro: a) 2.1736 kA, b) n = 0.02, c) 43.47 A, d) 15.69 MVA.
  VLp = 625e3; VLs = 12.5e3; P = 40e6; fp = 0.85;
  S = P / fp;
  ILs = S / (sqrt(3) * VLs);
  n = VLs / VLp;
  ILp = n * ILs;
  printf('ILs = %.6g kA\n', ILs / 1000);
  printf('n = %.6g\n', n);
  printf('ILp = %.6g A\n', ILp);
  printf('S por transformador = %.6g MVA\n', S / 3 / 1e6);
  printf('S de la planta = %.6g MVA\n', S / 1e6);
  printf('√3 VLp ILp = %.6g MVA\n', sqrt(3) * VLp * ILp / 1e6);
end
