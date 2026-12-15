function problema_14_8()
  % Problema 14.8 (Alexander y Sadiku, 3.ª ed., sección 14.3): ganancia en dB y fase en ω = 1 rad/s.
  % Cada H se evalúa en jω = j: HdB = 20 log10|H| y la fase en grados.
  jw = 1i;   % ω = 1 rad/s
  h = [0.05, 125, 10 * jw / (2 + jw), 3 / (1 + jw) + 6 / (2 + jw)];
  hdb = 20 * log10(abs(h));
  fase = angle(h) * 180 / pi;
  printf('a) HdB = %.6g dB\n', hdb(1));
  printf('a) fase = %.6g °\n', fase(1));
  printf('b) HdB = %.6g dB\n', hdb(2));
  printf('b) fase = %.6g °\n', fase(2));
  printf('c) HdB = %.6g dB\n', hdb(3));
  printf('c) fase = %.6g °\n', fase(3));
  printf('d) HdB = %.6g dB\n', hdb(4));
  printf('d) fase = %.6g °\n', fase(4));
end
