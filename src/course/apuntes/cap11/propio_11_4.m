function propio_11_4()
  % Ejemplo propio 11.4 (sección 11.6): el flujo de potencia por una línea entre dos barras (datos supuestos).
  % I = (VA − VB)/Z; SA = 3 VA I*; SB = 3 VB I*; pérdidas 3 I² Z; sin resistencia P = VA VB sen δ / X.
  % Resultado de los apuntes: SA = 108.16 − j7.81 MVA, SB = 101.68 − j29.41 MVA, pérdidas 6.48 + j21.60 MVA.
  R = 9.6; X = 32;                                  % Ω por fase
  VA = 132e3 / sqrt(3);                             % V rms de fase
  VB = 105.2e3 / sqrt(2) * exp(-1i * deg2rad(12));
  I = (VA - VB) / (R + 1i * X);
  SA = 3 * VA * conj(I);
  SB = 3 * VB * conj(I);
  perd = 3 * abs(I)^2 * (R + 1i * X);
  UA = 132e3; UB = abs(VB) * sqrt(3); delta = deg2rad(12);
  QA = @(r) imag(3 * VA * conj((VA - VB) / (r + 1i * X)));
  a = 0; b = R;
  for iter = 1:80
    m = (a + b) / 2;
    if QA(m) > 0
      a = m;
    else
      b = m;
    end
  end
  printf('|VB| entre fases = %.6g kV\n', UB / 1e3);
  printf('I = %.6g%+.6gj A\n', partes(I));
  printf('|I| = %.6g A\n', abs(I));
  printf('∠I = %.6g °\n', rad2deg(angle(I)));
  printf('SA = %.6g%+.6gj MVA\n', partes(SA / 1e6));
  printf('SB = %.6g%+.6gj MVA\n', partes(SB / 1e6));
  printf('pérdidas = %.6g%+.6gj MVA\n', partes(perd / 1e6));
  printf('SA − SB = %.6g%+.6gj MVA\n', partes((SA - SB) / 1e6));
  printf('P sin resistencia = %.6g MW\n', UA * UB * sin(delta) / X / 1e6);
  printf('P máxima sin resistencia = %.6g MW\n', UA * UB / X / 1e6);
  printf('QA sin resistencia = %.6g Mvar\n', (UA^2 - UA * UB * cos(delta)) / X / 1e6);
  printf('X/R con QA nula = %.6g\n', X / ((a + b) / 2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
