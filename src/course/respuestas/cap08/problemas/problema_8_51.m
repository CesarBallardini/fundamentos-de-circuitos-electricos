function problema_8_51()
  % Problema 8.51 (Alexander y Sadiku, 3.ª ed., sección 8.6): lazo LC con una corriente inicial, en forma simbólica.
  imprimir({'ω0 [rad/s]', '$1/\sqrt{LC}$'; 'v(t) [V]', '$-i_o\sqrt{L/C}\,\sin(t/\sqrt{LC})$'});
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
