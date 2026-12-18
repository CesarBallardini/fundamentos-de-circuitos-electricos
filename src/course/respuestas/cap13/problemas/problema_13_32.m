function problema_13_32()
  % Problema 13.32 (Alexander y Sadiku, 3.ª ed., sección 13.4): dos transformadores lineales en cascada.
  % Se refleja dos veces y se simplifica; la respuesta es una fórmula.
  Zent = ['$\dfrac{\omega^2R(L_a^2 + L_aL_b - M_a^2) + j\omega^3(L_a^2L_b + L_aL_b^2 - L_aM_b^2 - ' ...
          'L_bM_a^2)}{\omega^2(L_aL_b + L_b^2 - M_b^2) - j\omega R(L_a + L_b)}$'];
  printf('Zent = %s Ω\n', Zent);
end
