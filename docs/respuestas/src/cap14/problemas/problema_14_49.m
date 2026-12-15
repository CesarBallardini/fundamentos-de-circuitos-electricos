function problema_14_49()
  % Problema 14.49 (Alexander y Sadiku, 3.ª ed., sección 14.7): pasabajas de primer orden evaluado en ω = 2.
  % H = 4/(2 + j10ω): ωc = 2/10 rad/s; HdB y fase en ω = 2 rad/s.
  h = 4 / (2 + 10i * 2);   % en ω = 2 rad/s
  printf('ωc = %.6g rad/s\n', 2 / 10);
  printf('HdB en ω = 2 = %.6g dB\n', 20 * log10(abs(h)));
  printf('fase en ω = 2 = %.6g °\n', angle(h) * 180 / pi);
end
