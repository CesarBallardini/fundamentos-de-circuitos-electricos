function problema_de_practica_10_6()
  % Problema de práctica 10.6 (Alexander y Sadiku, 3.ª ed., sección 10.4, p. 424): dos frecuencias.
  % Figura 10.15: un circuito fasorial a 5 rad/s (30∠−90° V) y otro a 10 rad/s (2∠0° A).
  % Respuesta del libro: vo = 4.631 sen(5t − 81.12°) + 1.051 cos(10t − 86.24°) V.
  w1 = 5; w2 = 10;
  V5 = (-30i / 8) / (1/8 + 1i * w1 * 0.2 + 1 / (1i * w1));
  V10 = 2 / (1/8 + 1i * w2 * 0.2 + 1 / (1i * w2));
  printf('Vo a 5 rad/s = %.6g%+.6gj V\n', partes(V5));
  printf('Vo a 10 rad/s = %.6g%+.6gj V\n', partes(V10));
  printf('fase en seno del término de 5 rad/s = %.6g °\n', angle(V5) * 180 / pi + 90);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
