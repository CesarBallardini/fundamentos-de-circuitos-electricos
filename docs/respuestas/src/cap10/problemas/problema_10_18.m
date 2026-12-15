function problema_10_18()
  % Problema 10.18 (Alexander y Sadiku, 3.ª ed., sección 10.2): tres nodos y una fuente controlada por tensión.
  % Incógnitas [VA; VB; VC], con Vo = VC.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Is = pol(4, 45);
  Y1 = 1/(8 + 6i);                            % rama A-B
  Y2 = 1/(4 + 5i);                            % rama B-C
  A = [1/2 + Y1,  -Y1,                 0;     % nodo A
       -Y1 - 2,   Y1 + 1/(-1i) + Y2,  -Y2;    % nodo B (entra 2 VA)
       0,         -Y2,                 Y2 + 1/(-2i)];   % nodo C
  x = A \ [Is; 0; 0];
  Vo = x(3);
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
