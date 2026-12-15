function problema_10_13()
  % Problema 10.13 (Alexander y Sadiku, 3.ª ed., sección 10.2): dos nodos con impedancias complejas.
  % Incógnitas [VB; VC], con Vx = VB.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Vs = pol(40, 30);
  Z = 8 + 6i;                                 % rama B-C
  A = [1/(-2i) + 1/3 + 1/Z,  -1/Z;            % nodo B
       -1/Z,                 1/Z + 1/10];     % nodo C
  x = A \ [Vs/(-2i); 5];
  Vx = x(1);
  printf('Vx = %.6g%+.6gj V\n', partes(Vx));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
