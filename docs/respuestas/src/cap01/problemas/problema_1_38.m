function problema_1_38()
  % Problema 1.38 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía que entrega un motor de 10 hp.
  % W = P t, en MJ y en kWh.
  W = 10 * 746 * 30 * 60;   % J
  printf('W = %.6g MJ\n', W / 1e6);
  printf('W = %.6g kWh\n', W / (1000 * 3600));
end
