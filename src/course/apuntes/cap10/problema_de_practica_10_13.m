function problema_de_practica_10_13()
  % Problema de práctica 10.13 (Alexander y Sadiku, 3.ª ed., sección 10.8, p. 434): una fuente dependiente.
  % Figura 10.37, ω = 3000 rad/s, en kΩ, V y mA: nodos A y B; la fuente 2vo fija 2VB; io = (VA − 2VB)/3.
  % Respuesta del libro: vo = 0.2682 cos(3000t − 154.6°) V, io = 0.544 cos(3000t − 55.12°) mA.
  w = 3000;
  yc = 1i * w * 1e-6 * 1e3;
  yl = 1 / (1i * w * 2) * 1e3;
  A = [1/2 + yc + yl + 1/3,  -yl - 2/3;
       -yl,                  yl + 1];
  x = A \ [10/2; 0];
  printf('Vo = %.6g%+.6gj V\n', partes(x(2)));
  printf('Io = %.6g%+.6gj mA\n', partes((x(1) - 2 * x(2)) / 3));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
