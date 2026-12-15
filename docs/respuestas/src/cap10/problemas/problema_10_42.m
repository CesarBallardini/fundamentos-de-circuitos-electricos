function problema_10_42()
  % Problema 10.42 (Alexander y Sadiku, 3.ª ed., sección 10.4): superposición de dos fuentes de la misma frecuencia.
  % Superposición: cada fuente con la otra en corto.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Y = 1/(10i) + 1/50 + 1/(-40i) + 1/60;       % admitancia del nodo A-B
  V = @(v1, v2) (v1/(10i) + v2/60) / Y;
  Io = @(v1, v2) V(v1, v2)/(-40i) + (V(v1, v2) - v2)/60;   % la corriente del cable
  Io1 = Io(20, 0);                            % sólo la fuente de 20 V
  Io2 = Io(0, pol(30, 45));                   % sólo la fuente de 30∠45° V
  printf('Io'' = %.6g%+.6gi A\n', partes(Io1));
  printf('Io'''' = %.6g%+.6gi A\n', partes(Io2));
  printf('Io = %.6g%+.6gi A\n', partes(Io1 + Io2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
