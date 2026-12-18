function problema_13_69()
  % Problema 13.69 (Alexander y Sadiku, 3.ª ed., sección 13.6): carga de un autotransformador para la máxima potencia.
  % ZL/a^2 = Zth*; Pmáx = V^2/(4 R).
  a = 1 + 600 / 600;   % V2/V1
  Zth = 75 + 125j;
  printf('ZL = %s Ω\n', cplx(a^2 * conj(Zth)));
  printf('Pmáx = %.6g W\n', 120^2 / (4 * real(Zth)));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
