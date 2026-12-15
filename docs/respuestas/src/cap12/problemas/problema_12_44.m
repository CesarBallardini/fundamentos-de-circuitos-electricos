function problema_12_44()
  % Problema 12.44 (Alexander y Sadiku, 3.ª ed., sección 12.7): tensión y fp en la fuente de una delta de 12 + j5 kVA.
  % Ia = conj(S/3/VAN); Van = VAN + Ia (1 + j3); fp = P/|S| de 3 Van conj(Ia).
  vcarga = 240 / sqrt(3);
  ia = conj((12e3 + 5e3j) / 3 / vcarga);
  vs = vcarga + ia * (1 + 3j);
  s_fuente = 3 * vs * conj(ia);
  printf('VL fuente = %.6g V\n', sqrt(3) * abs(vs));
  printf('fp fuente = %.6g\n', real(s_fuente) / abs(s_fuente));
end
