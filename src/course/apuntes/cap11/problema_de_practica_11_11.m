function problema_de_practica_11_11()
  % Problema de práctica 11.11 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 476): potencia compleja de una carga.
  % S = Vrms Irms*; P = Re S, Q = Im S, fp = cos(∠S), Z = Vrms/Irms; comprobación Irms² Z = S.
  % Respuesta del libro: S = 44∠70° VA; P = 15.05 W, Q = 41.35 VAR; fp = 0.342 atrasado, Z = 94.06 + j258.4 Ω.
  V = 110 * exp(1i * deg2rad(85));   % V rms
  I = 0.4 * exp(1i * deg2rad(15));   % A rms
  S = V * conj(I);
  Z = V / I;
  if imag(S) > 0
    tipo = 'atrasado';
  else
    tipo = 'adelantado';
  end
  printf('S = %.6g%+.6gj VA\n', partes(S));
  printf('|S| = %.6g VA\n', abs(S));
  printf('∠S = %.6g °\n', rad2deg(angle(S)));
  printf('P = %.6g W\n', real(S));
  printf('Q = %.6g VAR\n', imag(S));
  printf('fp = %.6g\n', cos(angle(S)));
  printf('fp es = %s\n', tipo);
  printf('Z = %.6g%+.6gj Ω\n', partes(Z));
  printf('I² Z = %.6g%+.6gj VA\n', partes(abs(I)^2 * Z));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
