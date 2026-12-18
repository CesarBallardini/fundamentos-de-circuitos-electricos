function ejemplo_11_11()
  % Ejemplo 11.11 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 475): potencia compleja de una carga.
  % S = Vrms Irms*; fp = P/|S|; Z = V/I.
  % Respuesta del libro: S = 22.5 − j38.97 VA (45 VA, 22.5 W, −38.97 VAR), fp = 0.5 adelantado, Z = 40∠−60° Ω.
  V = 60 * exp(-1i * deg2rad(10));    % V, pico
  I = 1.5 * exp(1i * deg2rad(50));    % A, pico
  S = (V / sqrt(2)) * conj(I / sqrt(2));
  Z = V / I;
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('S = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('|S| = %.6g VA\n', abs(S));
  printf('P = %.6g W\n', real(S));
  printf('Q = %.6g VAR\n', imag(S));
  printf('fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('Z = %.6g%+.6gj Ω\n', real(Z), imag(Z));
end
