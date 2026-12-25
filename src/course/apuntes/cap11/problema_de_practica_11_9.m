function problema_de_practica_11_9()
  % Problema de práctica 11.9 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 472): fp y potencia aparente de una carga.
  % fp = cos(∠Z); S = Vrms Irms, Irms = Vrms/|Z|; comprobación con S = ½VI*.
  % Respuesta del libro: fp = 0.832 atrasado, S = 156 VA.
  V = 150 * exp(1i * deg2rad(10));   % V, pico
  Z = 60 + 40i;                      % Ω
  I = V / Z;
  S = V * conj(I) / 2;
  if imag(Z) > 0
    tipo = 'atrasado';
  else
    tipo = 'adelantado';
  end
  printf('fp = %.6g\n', cos(angle(Z)));
  printf('fp es = %s\n', tipo);
  printf('|S| = %.6g VA\n', abs(V) / sqrt(2) * abs(I) / sqrt(2));
  printf('S = %.6g%+.6gj VA\n', partes(S));
  printf('∠S = %.6g °\n', rad2deg(angle(S)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
