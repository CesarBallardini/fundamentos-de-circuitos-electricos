function problema_7_52()
  % Problema 7.52 (Alexander y Sadiku, 3.ª ed., sección 7.6): una llave que no cambia la corriente del inductor.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  i = 20 / 10;   % inductor en cortocircuito, antes y después
  printf('i, t < 0 = %.6g A\n', i);
  printf('i(t), t > 0 = %.6g A\n', i);
  printf('τ = %.6g s\n', 5 / par([10, 40]));
end
