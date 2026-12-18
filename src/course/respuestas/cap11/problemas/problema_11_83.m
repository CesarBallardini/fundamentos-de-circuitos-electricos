function problema_11_83()
  % Problema 11.83 (Alexander y Sadiku, 3.ª ed., sección 11.9): potencias a partir de fasores medidos.
  % S = ½V I* con amplitudes de pico; fp = P/|S|.
  S = 0.5 * 210 * exp(1i * deg2rad(60)) * conj(8 * exp(1i * deg2rad(25)));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) P = %.6g W\n', real(S));
  printf('b) |S| = %.6g VA\n', abs(S));
  printf('c) Q = %.6g VAR\n', imag(S));
  printf('d) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end
