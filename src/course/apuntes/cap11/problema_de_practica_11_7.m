function problema_de_practica_11_7()
  % Problema de práctica 11.7 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 469): valor eficaz de una onda triangular.
  % Irms² = (1/T)[∫₀¹ (4t)² dt + ∫₁² (4(2 − t))² dt] = (2 · 16/3)/2; P = Irms² · 9 Ω.
  % Respuesta del libro: Irms = 2.309 A, P = 48 W.
  T = 2; Im = 4; R = 9;          % s, A, Ω
  integral_tramo = Im^2 / 3;
  Irms = sqrt(2 * integral_tramo / T);
  printf('Irms = %.6g A\n', Irms);
  printf('P 9 Ω = %.6g W\n', Irms^2 * R);
  printf('Im/√3 = %.6g A\n', Im / sqrt(3));
end
