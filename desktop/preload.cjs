'use strict';
const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('keoVault', {
  get: () => ipcRenderer.invoke('keo-vault:get'),
  set: ({ value }) => ipcRenderer.invoke('keo-vault:set', value)
});
