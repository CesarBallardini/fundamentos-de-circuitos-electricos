function problema_de_practica_11_13()
  % Problema de práctica 11.13 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 479): la potencia de cada rama.
  % I2 = √(240/60)∠0°; Vb = (60 + j20)I2; I1 = Vb/(30 − j10); V = 20(I1 + I2) + Vb; S = |I|²Z en cada rama.
  % Respuesta del libro: V = 240.67∠21.45° V; 656 VA, 480 − j160 VA, 240 + j80 VA; total 1376 − j80 VA.
  R = 20; Z1 = 30 - 10i; Z2 = 60 + 20i;   % Ω
  I2 = sqrt(240 / 60);                    % A rms
  Vb = Z2 * I2;
  I1 = Vb / Z1;
  I = I1 + I2;
  V = R * I + Vb;
  S20 = abs(I)^2 * R;
  S1 = abs(I1)^2 * Z1;
  S2 = abs(I2)^2 * Z2;
  printf('V = %.6g%+.6gj V\n', partes(V));
  printf('I = %.6g%+.6gj A\n', partes(I));
  printf('S 20 Ω = %.6g VA\n', S20);
  printf('S rama 30 − j10 Ω = %.6g%+.6gj VA\n', partes(S1));
  printf('S rama 60 + j20 Ω = %.6g%+.6gj VA\n', partes(S2));
  printf('S total = %.6g%+.6gj VA\n', partes(V * conj(I)));
  printf('suma de las ramas = %.6g%+.6gj VA\n', partes(S20 + S1 + S2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
