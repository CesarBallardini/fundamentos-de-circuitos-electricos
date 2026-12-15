function ejemplo_10_14()
  % Ejemplo 10.14 (Alexander y Sadiku, 3.ª ed., sección 10.8, pp. 434–436): nodos con una fuente controlada.
  % Dos ecuaciones nodales; la fuente dependiente vale 0.2 Vx = 0.2 V1.
  % Respuesta del libro: V1 = 2.708∠−56.74° V, V2 = 6.911∠−80.72° V (errata: V1 = 2.708∠−56.73° V,
  % V2 = 6.914∠−80.70° V).
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Ya = 1/(2 + 2i) + 1/(-2i);                  % las dos ramas pasivas entre los nodos 1 y 2
  Yb = 1/(2 + 2i);                            % la rama hacia la fuente de 18∠30° V
  A = [1 + 1/(-1i) + Ya + 0.2,  -Ya;          % nodo 1 (sale 0.2 V1)
       -Ya - 0.2,               Ya + 1/(-1i) + Yb];   % nodo 2 (entra 0.2 V1)
  x = A \ [3; pol(18, 30)*Yb];
  V1 = x(1);
  V2 = x(2);
  printf('V1 = %.6g%+.6gi V\n', partes(V1));
  printf('V2 = %.6g%+.6gi V\n', partes(V2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
