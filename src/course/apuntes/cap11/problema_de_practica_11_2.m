function problema_de_practica_11_2()
  % Problema de práctica 11.2 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 462): potencia en una impedancia.
  % P = ½|I|²R con R = Re(Z); comprobación con V = ZI y ½VmIm cos(θv − θi).
  % Respuesta del libro: P = 927.2 W.
  I = 10 * exp(1i * deg2rad(30));    % A, pico
  Z = 20 * exp(1i * deg2rad(-22));   % Ω
  V = Z * I;
  S = V * conj(I) / 2;
  printf('P = %.6g W\n', abs(I)^2 * real(Z) / 2);
  printf('P con V e I = %.6g W\n', abs(V) * abs(I) * cos(angle(V) - angle(I)) / 2);
  printf('Q = %.6g VAR\n', imag(S));
  printf('V = %.6g%+.6gj V\n', partes(V));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
