function problema_10_60()
  % Problema 10.60 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin en dos pares de terminales.
  % Nodal en c y a para las tensiones a circuito abierto; Zth con las fuentes anuladas.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  A = [1/10 + 1/(5i) + 1/(-4i),  -1/(-4i);    % nodo c
       -1/(-4i),                 1/(-4i) + 1/4];   % nodo a
  x = A \ [20/10; 4];
  Vc = x(1); Va = x(2);
  Zth_a = par(4, -4i + par(10, 5i));
  Zth_b = par(-4i, par(10, 5i) + 4);
  printf('a) Zth = %.6g%+.6gi Ω\n', partes(Zth_a));
  printf('a) Vth = %.6g%+.6gi V\n', partes(Va));
  printf('b) Zth = %.6g%+.6gi Ω\n', partes(Zth_b));
  printf('b) Vth = %.6g%+.6gi V\n', partes(Vc - Va));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
