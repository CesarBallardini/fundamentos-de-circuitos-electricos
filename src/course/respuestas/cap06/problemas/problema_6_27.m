function problema_6_27()
  % Problema 6.27 (Alexander y Sadiku, 3.ª ed., sección 6.3): extremos de las combinaciones de cuatro capacitores.
  % Todas las combinaciones serie-paralelo de cuatro capacitores de 4 µF: la menor y la mayor.
  todas = combinaciones(4);
  printf('mínimo = %.6g µF\n', min(todas));
  printf('máximo = %.6g µF\n', max(todas));
end

function valores = combinaciones(n)
  % Capacitancias (µF) de todas las combinaciones serie-paralelo de n capacitores de 4 µF.
  if n == 1
    valores = 4;
    return
  end
  valores = [];
  for k = 1:n - 1
    for a = combinaciones(k)
      for b = combinaciones(n - k)
        valores = [valores, a + b, a * b / (a + b)];
      end
    end
  end
  valores = unique(round(valores * 1e12) / 1e12);
end
