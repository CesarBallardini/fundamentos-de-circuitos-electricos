function ejemplo_10_2()
  % Ejemplo 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2, p. 416): supernodo en ca.
  % Planteo nodal modificado: incógnitas [V1; V2; IV]. La suma de las potencias complejas absorbidas es
  % cero.
  % Respuesta del libro: V1 = 25.78∠−70.48° V, V2 = 31.41∠−87.18° V.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  yC = 1/(-3i); y4 = 1/4; yL = 1/(6i); y12 = 1/12;
  E = pol(10, 45);
  A = [yC + y4, -y4,             1;           % nodo 1: entran 3 A
       -y4,      y4 + yL + y12, -1;           % nodo 2
       1,       -1,              0];          % fuente: V1 - V2 = 10∠45°
  x = A \ [3; 0; E];
  V1 = x(1); V2 = x(2); IV = x(3);
  % Potencia compleja absorbida, S = V I* / 2: -j3 Ω, 4 Ω, j6 Ω, 12 Ω, fuente de 3 A, fuente de 10∠45° V.
  S = [V1*conj(yC*V1), (V1 - V2)*conj(y4*(V1 - V2)), V2*conj(yL*V2), V2*conj(y12*V2), ...
       (0 - V1)*conj(3), (V1 - V2)*conj(IV)] / 2;
  suma = sum(S);
  printf('V1 = %.6g%+.6gj V\n', partes(V1));
  printf('V2 = %.6g%+.6gj V\n', partes(V2));
  printf('suma de potencias complejas absorbidas = %.6g%+.6gj VA\n', partes(suma));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
