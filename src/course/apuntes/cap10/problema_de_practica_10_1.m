function problema_de_practica_10_1()
  % Problema de práctica 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2, p. 416): análisis nodal en ca.
  % Figura 10.3, ω = 2 rad/s: Is = 10∠−90° A, 2 Ω, 0.2 F (−j2.5 Ω), 2 H (j4 Ω), 4 Ω y la fuente 3vx = 3V1.
  % Respuesta del libro: v1(t) = 11.32 sen(2t + 60.01°) V, v2(t) = 33.02 sen(2t + 57.12°) V.
  w = 2;
  Is = -10i;
  yc = 1i * w * 0.2;
  yl = 1 / (1i * w * 2);
  A = [0.5 + yc,        -yc;              % nodo 1
       -yc - 3 * 0.25,  yc + yl + 0.25];  % nodo 2
  x = A \ [Is; 0];
  printf('V1 = %.6g%+.6gj V\n', partes(x(1)));
  printf('V2 = %.6g%+.6gj V\n', partes(x(2)));
  printf('fase de v1 en seno = %.6g °\n', angle(x(1)) * 180 / pi + 90);
  printf('fase de v2 en seno = %.6g °\n', angle(x(2)) * 180 / pi + 90);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
