function problema_2_22()
  % Problema 2.22 (Alexander y Sadiku, 3.ª ed., sección 2.4): potencia de una fuente de corriente controlada.
  % LCK en M y ley de Ohm en el lazo de 4 Ω y 6 Ω (figura 2.86).
  Vo = -40 / 9;           % de Vo = -4 (10 + 2 Vo)
  i = 10 + 2 * Vo;        % corriente que sube de M a TL y baja por el 6 Ω
  v_M = (4 + 6) * i;
  printf('Vo = %.6g V\n', Vo);
  printf('p absorbida 2Vo = %.6g W\n', -v_M * 2 * Vo);
end
