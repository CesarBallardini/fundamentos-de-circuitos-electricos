function problema_8_7()
  % Problema 8.7 (Alexander y Sadiku, 3.ª ed., sección 8.3): tipo de respuesta de un RLC serie.
  R = 10e3;  L = 0.1e-3;  C = 10e-6;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  imprimir({'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'caso', tipo(alfa, omega0)});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end

function texto = tipo(alfa, omega0)
  % Tipo de amortiguamiento a partir de alfa y omega0.
  if abs(alfa - omega0) <= 1e-9 * max(abs(alfa), abs(omega0))
    texto = 'críticamente amortiguado';
  elseif alfa > omega0
    texto = 'sobreamortiguado';
  else
    texto = 'subamortiguado';
  end
end
