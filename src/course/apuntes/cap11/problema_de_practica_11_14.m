function problema_de_practica_11_14()
  % Problema de práctica 11.14 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 480): dos cargas en paralelo.
  % Qk = ±Pk tan(acos fp); S = S1 + S2; fp = P/|S|.
  % Respuesta del libro: fp = 0.9972 adelantado, S = 6 − j0.4495 kVA.
  S1 = 2 - 1i * 2 * tan(acos(0.75));   % kVA, adelantado
  S2 = 4 + 1i * 4 * tan(acos(0.95));   % kVA, atrasado
  S = S1 + S2;
  if imag(S) > 0
    tipo = 'atrasado';
  else
    tipo = 'adelantado';
  end
  printf('S1 = %.6g%+.6gj kVA\n', partes(S1));
  printf('S2 = %.6g%+.6gj kVA\n', partes(S2));
  printf('S = %.6g%+.6gj kVA\n', partes(S));
  printf('fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('|S| = %.6g kVA\n', abs(S));
  printf('|S1| + |S2| = %.6g kVA\n', abs(S1) + abs(S2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
